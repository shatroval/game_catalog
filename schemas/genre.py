from pydantic import BaseModel, ConfigDict, Field


class GenreCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    name: str = Field(min_length=1, max_length=100)
    description: str | None = Field(default=None, max_length=500)


class GenreRead(GenreCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int