import logging

from fastapi import (
    HTTPException,
    status,
    BackgroundTasks,
)

from .crud import (
    storage,
)
from schemas.movie import Movie

log = logging.getLogger(__name__)


def prefetch_movie(
    slug: str,
) -> Movie:
    movie: Movie | None = storage.get_by_slug(slug=slug)
    if movie:
        return movie

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Movie {slug!r} not found",
    )


def save_storage_state(
    background_tasks: BackgroundTasks,
):
    # сначала код для выполнения до входа внутрь view функции
    yield
    # после yield код для выполнения после покидания view функции
    log.info("Add background task to save storage")
    background_tasks.add_task(storage.save_state)
