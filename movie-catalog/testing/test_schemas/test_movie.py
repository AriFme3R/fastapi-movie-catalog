from schemas.movie import (
    Movie,
    MovieCreate,
    MoviePartialUpdate,
    MovieUpdate,
)

from unittest import TestCase


class BookCreateTestCase(TestCase):
    def test_movie_can_be_created_from_create_schema(self) -> None:
        movie_in = MovieCreate(
            slug="some-slug",
            description="some desc",
            title="some title",
            duration=100,
            year=2025,
        )
        movie = Movie(**movie_in.model_dump())

        self.assertEqual(movie_in.slug, movie.slug)
        self.assertEqual(movie_in.description, movie.description)
        self.assertEqual(movie_in.title, movie.title)
        self.assertEqual(movie_in.duration, movie.duration)
        self.assertEqual(movie_in.year, movie.year)
