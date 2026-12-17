from typing import Annotated

from pydantic import (
    BaseModel, ConfigDict, EmailStr,
    Field, StringConstraints
)


class UserCreate(BaseModel):
    username: Annotated[
        str,
        StringConstraints(
            strip_whitespace=True,
            min_length=1,
            max_length=100
        )
    ]
    email: EmailStr = Field(max_length=150)
    password: str = Field(min_length=8, max_length=128)


class UserUpdate(BaseModel):
    username: Annotated[
        str,
        StringConstraints(
            strip_whitespace=True,
            min_length=1,
            max_length=100
        )
    ]
    email: EmailStr = Field(max_length=150)
    password: str | None = Field(
        default=None, min_length=8, max_length=128
    )


class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    username: str
    email: EmailStr
    role: str