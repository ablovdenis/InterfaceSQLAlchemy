from typing import Annotated

from fastapi import APIRouter, Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from BusinessLogic import auth
from Schems.auth import Credentials, PasswordIn, RefreshIn, Tokens, User

router = APIRouter(prefix="/api")
bearer = HTTPBearer(auto_error=False)


async def current_user(
    header: Annotated[HTTPAuthorizationCredentials | None, Depends(bearer)],
) -> User:
    return await auth.authenticate(header.credentials if header else "")


Me = Annotated[User, Depends(current_user)]


def require_admin(me: Me) -> None:
    auth.ensure_admin(me)


@router.post("/register")
async def register(data: Credentials) -> Tokens:
    return await auth.register(data)


@router.post("/login")
async def login(data: Credentials) -> Tokens:
    return await auth.login(data)


@router.post("/refresh")
async def refresh(data: RefreshIn) -> Tokens:
    return await auth.refresh(data.refresh)


@router.delete("/me", status_code=204)
async def delete_account(me: Me, data: PasswordIn) -> None:
    await auth.delete_account(me, data.password)
