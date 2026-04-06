import logging

from fastapi import (
    FastAPI,
    Request,
)

from api import router as api_router
from app_lifespan import lifespan
from core import config

import uvicorn

logging.basicConfig(
    level=config.LOG_LEVEL,
    format=config.LOG_FORMAT,
)

app = FastAPI(
    title="Movie-catalog",
    lifespan=lifespan,
)

app.include_router(api_router)


@app.get("/")
def read_root(
    request: Request,
    name: str = "World",
) -> dict[str, str]:
    docs_url = request.url.replace(
        path="/docs",
        query={},
    )
    return {
        "message": f"Hello {name}",
        "docs": str(docs_url),
    }


if __name__ == "__main__":
    uvicorn.run("main:app")
