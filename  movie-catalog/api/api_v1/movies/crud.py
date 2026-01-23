from pydantic import BaseModel

from schemas.movie import (
    Movie,
    MovieCreate,
)


class MoviesStorage(BaseModel):
    slug_to_movie: dict[str, Movie] = {}

    def get(self) -> list[Movie]:
        return list(self.slug_to_movie.values())

    def get_by_slug(self, slug: str) -> Movie | None:
        return self.slug_to_movie.get(slug)

    def create(self, movie_in: MovieCreate) -> Movie:
        movie = Movie(
            **movie_in.model_dump(),
        )
        self.slug_to_movie[movie.slug] = movie
        return movie

    def delete_by_slug(self, slug: str) -> None:
        self.slug_to_movie.pop(slug, None)

    def delete(self, movie: Movie) -> None:
        self.delete_by_slug(slug=movie.slug)


storage = MoviesStorage()

storage.create(
    MovieCreate(
        slug="Harry",
        title="Harry Potter",
        description="Some description",
        year=2002,
        duration=150,
    ),
)
storage.create(
    MovieCreate(
        slug="Ring",
        title="Lord's of the ring",
        description="Some description",
        year=2000,
        duration=200,
    ),
)
