from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, HttpUrl


class NewsBase(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    url: HttpUrl | None = None
    text: str | None = Field(default=None, max_length=10000)
    author: str = Field(min_length=1, max_length=100)

    model_config = ConfigDict(str_strip_whitespace=True)


class NewsCreate(NewsBase):
    points: int = Field(default=0, ge=0)


class NewsUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    url: HttpUrl | None = None
    text: str | None = Field(default=None, max_length=10000)
    author: str | None = Field(default=None, min_length=1, max_length=100)
    points: int | None = Field(default=None, ge=0)

    model_config = ConfigDict(str_strip_whitespace=True)


class NewsResponse(NewsBase):
    id: int
    points: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)