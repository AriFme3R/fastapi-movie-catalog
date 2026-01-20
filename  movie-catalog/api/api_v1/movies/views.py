import random
from typing import Annotated

from fastapi import (
    Depends,
    APIRouter,
    status,
)

from .dependencies import (
    prefetch_movie,
)
from .crud import MOVIES
from schemas.movie import (
    Movie,
    MovieCreate,
)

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
    movie_create: MovieCreate,
):
    return Movie(
        id=random.randint(5, 20),
        **movie_create.model_dump(),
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
