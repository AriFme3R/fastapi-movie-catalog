from fastapi import (
    FastAPI,
    Request,
)

from schemas.movie import Movie


app = FastAPI(title="Movie-catalog")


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


@app.get(
    "/movies/",
    response_model=list[Movie],
)
def read_movies_list():
    return MOVIES
