from pydantic import BaseModel, ConfigDict, Field


class DeveloperCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    name: str = Field(min_length=1, max_length=150)
    country: str = Field(min_length=1, max_length=100)


class DeveloperRead(DeveloperCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int