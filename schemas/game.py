from datetime import date

from pydantic import BaseModel, ConfigDict, Field


class GameCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    title: str = Field(min_length=1, max_length=150)
    description: str = Field(min_length=1, max_length=2000)
    release_date: date
    genre_id: int = Field(gt=0)
    developer_id: int = Field(gt=0)


class GameRead(GameCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    genre_name: str
    developer_name: str