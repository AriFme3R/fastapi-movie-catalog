import logging

from typing import cast, Iterable

from pydantic import (
    BaseModel,
)
from redis import Redis

from schemas.movie import (
    Movie,
    MovieCreate,
    MovieUpdate,
    MoviePartialUpdate,
)

from core import config

log = logging.getLogger(__name__)

redis = Redis(
    host=config.REDIS_HOST,
    port=config.REDIS_PORT,
    db=config.REDIS_DB_MOVIES,
    decode_responses=True,
)


class MovieBaseError(Exception):
    pass


class MovieAlreadyExists(MovieBaseError):
    pass


class MoviesStorage(BaseModel):

    def get(self) -> list[Movie]:
        return [
            Movie.model_validate_json(value)
            for value in cast(
                Iterable[str],
                redis.hvals(name=config.REDIS_NAME_HASH_MOVIES),
            )
        ]

    def get_by_slug(self, slug: str) -> Movie | None:
        data = redis.hget(
            name=config.REDIS_NAME_HASH_MOVIES,
            key=slug,
        )
        if data:
            assert isinstance(data, str)
            return Movie.model_validate_json(data)
        return None

    def exists(self, slug: str) -> bool:
        return cast(
            bool,
            redis.hexists(
                name=config.REDIS_NAME_HASH_MOVIES,
                key=slug,
            ),
        )

    @classmethod
    def save_movie(cls, movie: Movie) -> None:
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

    def create_or_raise_if_exists(self, movie_in: MovieCreate) -> Movie:
        if not self.exists(movie_in.slug):
            return self.create(movie_in=movie_in)
        raise MovieAlreadyExists(movie_in.slug)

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
