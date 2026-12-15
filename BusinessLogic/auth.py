from datetime import datetime, timezone
from typing import Literal

from BusinessLogic.errors import to_business_error
from Exceptions.BusinessLogic.errors import BusinessError
from Exceptions.Infrastructure.JWTToken.errors import InvalidTokenError
from Exceptions.Infrastructure.DataBase.errors import DataBaseError
from Infrastructure.DataBase.Repositories import accounts
from Infrastructure.JWTToken.token import build_token, read_token
from Infrastructure.Security.password import check_password, hash_password
from Schems.auth import Credentials, TokenData, Tokens, User
from settings import settings


async def _tokens(name: str) -> Tokens:
    try:
        user = await accounts.user(name)
    except DataBaseError as error:
        raise to_business_error(error) from error
    if user is None:
        raise BusinessError("unauthorized", "Требуется вход в систему")
    reg = user.registered_at.isoformat()
    now = int(datetime.now(timezone.utc).timestamp())
    return Tokens(
        access=build_token(TokenData(sub=name, reg=reg, kind="access",
                                     exp=now + settings.ACCESS_TOKEN_EXPIRE_TIME_IN_SECONDS)),
        refresh=build_token(TokenData(sub=name, reg=reg, kind="refresh",
                                      exp=now + settings.REFRESH_TOKEN_EXPIRE_TIME_IN_SECONDS)))


async def register(data: Credentials) -> Tokens:
    try:
        await accounts.register(data.name, hash_password(data.password))
    except DataBaseError as error:
        raise to_business_error(error) from error
    return await _tokens(data.name)


async def login(data: Credentials) -> Tokens:
    try:
        account = await accounts.credentials(data.name)
    except DataBaseError as error:
        raise to_business_error(error) from error
    if account is None or not check_password(data.password, account.password_hash):
        raise BusinessError("unauthorized", "Неверное имя или пароль")
    return await _tokens(data.name)


async def authenticate(token: str, kind: Literal["access", "refresh"] = "access") -> User:
    denied = BusinessError("unauthorized", "Требуется вход в систему")
    try:
        data = read_token(token)
    except InvalidTokenError as error:
        raise denied from error
    try:
        user = await accounts.user(data.sub)
    except DataBaseError as error:
        raise to_business_error(error) from error
    if data.kind != kind or user is None or user.registered_at.isoformat() != data.reg:
        raise denied
    return user


def ensure_admin(user: User) -> None:
    if not user.is_admin:
        raise BusinessError("forbidden", "Доступно только администратору")


async def refresh(token: str) -> Tokens:
    return await _tokens((await authenticate(token, "refresh")).name)


async def delete_account(user: User, password: str) -> None:
    try:
        account = await accounts.credentials(user.name)
        if account is None or not check_password(password, account.password_hash):
            raise BusinessError("invalid", "Неверный пароль")
        await accounts.delete(user.id)
    except DataBaseError as error:
        raise to_business_error(error) from error
