from schemas.movie import (
    Movie,
    MovieCreate,
    MoviePartialUpdate,
    MovieUpdate,
)

from unittest import TestCase

from pydantic import ValidationError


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

    def test_movie_slug_too_short(self) -> None:
        with self.assertRaises(ValidationError) as exc_info:
            MovieCreate(
                slug="r",
                title="some title",
                description="some desc",
                duration=100,
                year=2025,
            )

        detail_exception = exc_info.exception.errors()[0]
        expected = "string_too_short"
        self.assertEqual(expected, detail_exception["type"])

    def test_movie_slug_too_short_with_regex(self) -> None:
        with self.assertRaisesRegex(
            expected_exception=ValidationError,
            expected_regex="String should have at least 3 characters",
        ):
            MovieCreate(
                slug="r",
                title="some title",
                description="some desc",
                duration=100,
                year=2025,
            )

    def test_movie_create_accepts_different_slug(self) -> None:
        slugs = [
            "foobar",
            # "r",
            # "qr",
            "some-slug",
            # "new-some-slug" * 10,
        ]
        for slug in slugs:
            with self.subTest(slug=slug, msg=f"test-slug-{slug}"):
                movie_in = MovieCreate(
                    slug=slug,
                    title="some title",
                    description="some desc",
                    duration=100,
                    year=2025,
                )
                self.assertEqual(slug, movie_in.slug)

    def test_movie_create_accepts_different_pages(self) -> None:
        durations = [
            10,
            15,
            # 30.3,
            100,
            # 100.3,
        ]
        for duration in durations:
            with self.subTest(duration=duration, msg=f"test-slug-{duration}"):
                movie_in = MovieCreate(
                    slug="some-slug",
                    title="some title",
                    description="some desc",
                    duration=duration,
                    year=2025,
                )
                self.assertEqual(duration, movie_in.duration)


class MovieUpdateTestCase(TestCase):
    def test_movie_can_be_updated_from_create_schema(self) -> None:
        source_title = "some title"
        source_description = "some description"
        source_duration = 100
        source_year = 2025

        movie = Movie(
            slug="some-slug",
            title=source_title,
            description=source_description,
            duration=source_duration,
            year=source_year,
        )

        movie_in = MovieUpdate(
            title="new title",
            description="new desc",
            duration=200,
            year=2026,
        )

        for field, value in movie_in:
            setattr(movie, field, value)

        self.assertEqual(movie_in.title, movie.title)
        self.assertEqual(movie_in.description, movie.description)
        self.assertEqual(movie_in.duration, movie.duration)
        self.assertEqual(movie_in.year, movie.year)


class MoviePartialUpdateTestCase(TestCase):
    def test_movie_can_be_partial_updated_from_create_schema(self) -> None:
        source_title = "some title"
        source_description = "some description"
        source_duration = 100
        source_year = 2025

        movie = Movie(
            slug="some-slug",
            title=source_title,
            description=source_description,
            duration=source_duration,
            year=source_year,
        )

        movie_in = MoviePartialUpdate(
            title="new title",
        )

        for field, value in movie_in.model_dump(exclude_unset=True).items():
            setattr(movie, field, value)

        self.assertEqual(movie_in.title, movie.title)

        self.assertEqual(source_description, movie.description)
        self.assertEqual(source_duration, movie.duration)
        self.assertEqual(source_year, movie.year)

    def test_movie_with_empty_update(self) -> None:
        source_title = "some title"
        source_description = "some description"
        source_duration = 100
        source_year = 2025

        movie = Movie(
            slug="some-slug",
            title=source_title,
            description=source_description,
            duration=source_duration,
            year=source_year,
        )

        movie_in = MoviePartialUpdate()

        for field, value in movie_in.model_dump(exclude_unset=True).items():
            setattr(movie, field, value)

        self.assertEqual(source_title, movie.title)
        self.assertEqual(source_description, movie.description)
        self.assertEqual(source_duration, movie.duration)
        self.assertEqual(source_year, movie.year)
