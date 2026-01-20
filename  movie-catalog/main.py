from typing import Annotated

from fastapi import (
    FastAPI,
    Request,
    HTTPException,
    status,
    Depends,
)

from api import router as api_router

from schemas.movie import Movie


app = FastAPI(
    title="Movie-catalog",
)

app.include_router(api_router)


@app.get("/")
def read_root(
    request: Request,
    name: str = "World",
):
    docs_url = request.url.replace(
        path="/docs",
        query={},
    )
    return {
        "message": f"Hello {name}",
        "docs": str(docs_url),
    }


MOVIES = [
    Movie(
        id=1,
        title="Harry Potter",
        description="Some description",
        year=2002,
        duration=150,
    ),
    Movie(
        id=2,
        title="Lord's of the ring",
        description="Some description",
        year=2000,
        duration=200,
    ),
]


def prefetch_movie(
    movie_id: int,
) -> Movie:
    movie: Movie | None = next(
        (movie for movie in MOVIES if movie.id == movie_id),
        None,
    )
    if movie:
        return movie

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, detail=f"Movie {movie_id!r} not found"
    )


@app.get(
    "/movies/",
    response_model=list[Movie],
)
def read_movies_list():
    return MOVIES


@app.get(
    "/movies/{movie_id}",
    response_model=Movie,
)
def get_movie_details_by_id(
    movie: Annotated[
        Movie,
        Depends(prefetch_movie),
    ],
) -> Movie:
    return movie
