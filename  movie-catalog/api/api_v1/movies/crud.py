import logging

from pydantic import (
    BaseModel,
    ValidationError,
)

from schemas.movie import (
    Movie,
    MovieCreate,
    MovieUpdate,
    MoviePartialUpdate,
)

from core.config import FILEPATH_TO_STORAGE

log = logging.getLogger(__name__)


class MoviesStorage(BaseModel):
    slug_to_movie: dict[str, Movie] = {}

    def save_state(self) -> None:
        FILEPATH_TO_STORAGE.write_text(self.model_dump_json(indent=2))
        log.info("Saved movies to storage file.")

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
        return list(self.slug_to_movie.values())

    def get_by_slug(self, slug: str) -> Movie | None:
        return self.slug_to_movie.get(slug)

    def create(self, movie_in: MovieCreate) -> Movie:
        movie = Movie(
            **movie_in.model_dump(),
        )
        self.slug_to_movie[movie.slug] = movie
        self.save_state()
        return movie

    def delete_by_slug(self, slug: str) -> None:
        self.slug_to_movie.pop(slug, None)
        self.save_state()

    def delete(self, movie: Movie) -> None:
        self.delete_by_slug(slug=movie.slug)

    def update(
        self,
        movie: Movie,
        movie_in: MovieUpdate,
    ) -> Movie:
        for field, value in movie_in:
            setattr(movie, field, value)
        self.save_state()
        return movie

    def update_partial(
        self,
        movie: Movie,
        movie_in: MoviePartialUpdate,
    ) -> Movie:
        for field, value in movie_in.model_dump(exclude_unset=True).items():
            setattr(movie, field, value)
        self.save_state()
        return movie


storage = MoviesStorage()
