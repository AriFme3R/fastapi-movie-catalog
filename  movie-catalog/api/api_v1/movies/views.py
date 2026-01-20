import random
from typing import Annotated

from fastapi import (
    Depends,
    APIRouter,
    status,
    Form,
)

from .dependencies import (
    prefetch_movie,
)
from .crud import MOVIES
from schemas.movie import Movie

router = APIRouter(prefix="/movies", tags=["Movies"])


@router.get(
    "/",
    response_model=list[Movie],
)
def read_movies_list():
    return MOVIES


@router.post(
    "/",
    response_model=Movie,
    status_code=status.HTTP_201_CREATED,
)
def create_movie(
    title: Annotated[str, Form()],
    description: Annotated[str, Form()],
    year: Annotated[int, Form()],
    duration: Annotated[int, Form()],
):
    return Movie(
        id=random.randint(5, 20),
        title=title,
        description=description,
        year=year,
        duration=duration,
    )


@router.get(
    "/{movie_id}",
    response_model=Movie,
)
def get_movie_details_by_id(
    movie: Annotated[
        Movie,
        Depends(prefetch_movie),
    ],
) -> Movie:
    return movie
