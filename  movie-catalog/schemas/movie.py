from annotated_types import (
    MinLen,
    MaxLen,
)

from typing import Annotated

from pydantic import BaseModel


class MovieBase(BaseModel):
    slug: str
    title: str
    description: str
    year: int
    duration: int


class MovieCreate(MovieBase):
    """
    Модель для создания фильма
    """

    slug: Annotated[
        str,
        MinLen(3),
        MaxLen(30),
    ]


class Movie(MovieBase):
    """
    Модель фильма
    """
