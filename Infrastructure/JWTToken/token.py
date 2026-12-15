from jose import jwt
from jose.exceptions import JWTError
from pydantic import ValidationError

from Exceptions.Infrastructure.JWTToken.errors import InvalidTokenError
from Schems.auth import TokenData
from settings import settings


def build_token(data: TokenData) -> str:
    claims: dict[str, str | int] = {"sub": data.sub, "reg": data.reg, "kind": data.kind, "exp": data.exp}
    return jwt.encode(claims, settings.JWT_SECRET, settings.ALGORITHM)


def read_token(token: str) -> TokenData:
    try:
        claims = jwt.decode(token, settings.JWT_SECRET, [settings.ALGORITHM])
        return TokenData.model_validate(claims)
    except (JWTError, ValidationError) as error:
        raise InvalidTokenError from error
