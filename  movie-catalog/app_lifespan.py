from contextlib import asynccontextmanager

from fastapi import FastAPI

from api.api_v1.movies.crud import storage


@asynccontextmanager
async def lifespan(app: FastAPI):
    # действия до запуска приложения
    storage.init_storage_from_state()
    yield  # ставим функция на паузу на время работы приложения
    # выполняем завершение работы,
    # закрываем соединения, финально сохраняем файлы
