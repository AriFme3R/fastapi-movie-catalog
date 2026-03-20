import logging
from pydoc import classify_class_attrs

from pydantic import (
    BaseModel,
    ValidationError,
)
from redis import Redis

from schemas.movie import (
    Movie,
    MovieCreate,
    MovieUpdate,
    MoviePartialUpdate,
)

from core.config import FILEPATH_TO_STORAGE
from core import config

log = logging.getLogger(__name__)

redis = Redis(
    host=config.REDIS_HOST,
    port=config.REDIS_PORT,
    db=config.REDIS_DB_MOVIES,
    decode_responses=True,
)


class MoviesStorage(BaseModel):
    slug_to_movie: dict[str, Movie] = {}

    def save_state(self) -> None:
        FILEPATH_TO_STORAGE.write_text(self.model_dump_json(indent=2))
        log.info("Saved movie to storage file.")

    @classmethod
    def from_state(cls):
        if not FILEPATH_TO_STORAGE.exists():
            log.info("Movies storage file doesn't exist.")
            return MoviesStorage()
        return cls.model_validate_json(FILEPATH_TO_STORAGE.read_text())

    def init_storage_from_state(self) -> None:
        try:
            data = MoviesStorage.from_state()
        except ValidationError:
            self.save_state()
            log.warning("Rewritten storage file of validation error.")
            return

        self.slug_to_movie.update(
            data.slug_to_movie,
        )
        log.warning("Recovered data from storage file.")

    def get(self) -> list[Movie]:
        return [
            Movie.model_validate_json(value)
            for value in redis.hvals(name=config.REDIS_NAME_HASH_MOVIES)
        ]

    def get_by_slug(self, slug: str) -> Movie | None:
        data = redis.hget(
            name=config.REDIS_NAME_HASH_MOVIES,
            key=slug,
        )
        if data:
            return Movie.model_validate_json(data)
        return None

    @classmethod
    def save_movie(cls, movie: Movie):
        redis.hset(
            name=config.REDIS_NAME_HASH_MOVIES,
            key=movie.slug,
            value=movie.model_dump_json(),
        )

    def create(self, movie_in: MovieCreate) -> Movie:
        movie = Movie(
            **movie_in.model_dump(),
        )
        self.save_movie(movie=movie)
        log.info("Created movie %s", movie)
        return movie

    def delete_by_slug(self, slug: str) -> None:
        redis.hdel(
            config.REDIS_NAME_HASH_MOVIES,
            slug,
        )

    def delete(self, movie: Movie) -> None:
        self.delete_by_slug(slug=movie.slug)

    def update(
        self,
        movie: Movie,
        movie_in: MovieUpdate,
    ) -> Movie:
        for field, value in movie_in:
            setattr(movie, field, value)
        self.save_movie(movie=movie)
        return movie

    def update_partial(
        self,
        movie: Movie,
        movie_in: MoviePartialUpdate,
    ) -> Movie:
        for field, value in movie_in.model_dump(exclude_unset=True).items():
            setattr(movie, field, value)
        self.save_movie(movie=movie)
        return movie


storage = MoviesStorage()
