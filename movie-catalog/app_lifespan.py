from contextlib import asynccontextmanager

from fastapi import FastAPI


@asynccontextmanager
async def lifespan(app: FastAPI):
    # действия до запуска приложения
    yield  # ставим функция на паузу на время работы приложения
    # выполняем завершение работы,
    # закрываем соединения, финально сохраняем файлы
