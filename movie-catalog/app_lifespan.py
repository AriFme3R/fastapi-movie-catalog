from contextlib import asynccontextmanager
from typing import AsyncIterator

from fastapi import FastAPI


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    # действия до запуска приложения
    yield  # ставим функция на паузу на время работы приложения
    # выполняем завершение работы,
    # закрываем соединения, финально сохраняем файлы
