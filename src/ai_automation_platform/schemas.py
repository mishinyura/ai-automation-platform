from typing import Literal

from pydantic import BaseModel, Field


class Article(BaseModel):
    title: str
    url: str
    summary: str
    published: str


class GetNewsArgs(BaseModel):
    source: Literal["habr", "techcrunch"]
    limit: int = Field(ge=1, le=10)