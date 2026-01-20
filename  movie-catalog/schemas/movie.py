import random

from pydantic import BaseModel


class MovieBase(BaseModel):
    title: str
    description: str
    year: int
    duration: int


class MovieCreate(MovieBase):
    """
    Модель для создания фильма
    """


class Movie(MovieBase):
    """
    Модель фильма
    """

    id: int
