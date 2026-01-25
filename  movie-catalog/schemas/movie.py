from annotated_types import (
    MinLen,
    MaxLen,
)

from typing import Annotated

from pydantic import BaseModel


class MovieBase(BaseModel):
    title: str
    description: Annotated[
        str,
        MaxLen(200),
    ] = ""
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


class MovieUpdate(MovieBase):
    """
    Модель для обновления данных о фильме
    """

    description: Annotated[
        str,
        MaxLen(200),
    ]


class Movie(MovieBase):
    """
    Модель фильма
    """

    slug: str
