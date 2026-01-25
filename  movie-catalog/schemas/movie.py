from annotated_types import (
    MinLen,
    MaxLen,
)

from typing import Annotated

from pydantic import BaseModel

DescriptionString = Annotated[
    str,
    MaxLen(200),
]


class MovieBase(BaseModel):
    title: str
    description: DescriptionString = ""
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

    description: DescriptionString


class MoviePartialUpdate(MovieBase):
    """
    Модель для частичного обновления данных о фильме
    """

    title: str | None = None
    description: DescriptionString | None = None
    year: int | None = None
    duration: int | None = None


class MovieRead(MovieBase):
    """
    Модель для чтения данных
    """

    slug: str


class Movie(MovieBase):
    """
    Модель фильма
    """

    slug: str
    notes: int = 42
