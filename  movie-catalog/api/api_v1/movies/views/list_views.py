from fastapi import (
    APIRouter,
    status,
    HTTPException,
)
from fastapi.params import Depends

from api.api_v1.movies.crud import storage, MovieAlreadyExists
from api.api_v1.movies.dependencies import (
    api_token_or_user_auth_required,
)
from schemas.movie import (
    Movie,
    MovieCreate,
    MovieRead,
)

router = APIRouter(
    prefix="/movies",
    tags=["Movies"],
    dependencies=[
        Depends(api_token_or_user_auth_required),
    ],
    responses={
        status.HTTP_401_UNAUTHORIZED: {
            "description": "Unauthorized. Only for unsafe methods.",
            "content": {
                "application/json": {
                    "example": {
                        "detail": "Invalid API token",
                    },
                }
            },
        }
    },
)


@router.get(
    "/",
    response_model=list[MovieRead],
)
def read_movies_list() -> list[Movie]:
    return storage.get()


@router.post(
    "/",
    response_model=MovieRead,
    status_code=status.HTTP_201_CREATED,
    responses={
        status.HTTP_409_CONFLICT: {
            "description": "Book already exists.",
            "content": {
                "application/json": {
                    "example": {
                        "detail": "Book with slug={name} already exists.",
                    },
                }
            },
        }
    },
)
def create_movie(
    movie_in: MovieCreate,
) -> Movie:
    try:
        return storage.create_or_raise_if_exists(movie_in=movie_in)
    except MovieAlreadyExists:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Movie with slug={movie_in.slug!r} already exists.",
        )
