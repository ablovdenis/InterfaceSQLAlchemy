from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field, field_validator


class Credentials(BaseModel):
    name: str = Field(min_length=1, max_length=50, pattern=r"^[^/]*$", examples=["Доходяга227", "Фастапец", "xXXМетастазXXx"])
    password: str = Field(min_length=6)

    @field_validator("password")
    @classmethod
    def bcrypt_limit(cls, value: str) -> str:
        if len(value.encode()) > 72:  # bcrypt учитывает только 72 байта
            raise ValueError("Слишком длинный пароль")
        return value

class Account(BaseModel):
    player_id: int
    password_hash: str
    is_admin: bool

class User(BaseModel):
    id: int
    name: str
    is_admin: bool
    registered_at: datetime

class Tokens(BaseModel):
    access: str
    refresh: str

class RefreshIn(BaseModel):
    refresh: str


class PasswordIn(BaseModel):
    password: str = Field(max_length=72)


class TokenData(BaseModel):
    sub: str
    reg: str
    kind: Literal["access", "refresh"]
    exp: int
