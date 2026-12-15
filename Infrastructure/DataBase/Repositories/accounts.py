from Infrastructure.DataBase.Repositories.base import call, call_int, fetch
from Schems.auth import Account, User


async def register(name: str, password_hash: str) -> int:
    return await call_int("SELECT fn_register(:n, :h)", {"n": name, "h": password_hash})


async def credentials(name: str) -> Account | None:
    found = await fetch(Account, "SELECT * FROM fn_credentials(:n)", {"n": name})
    return found[0] if found else None


async def user(name: str) -> User | None:
    found = await fetch(User, "SELECT id, name, is_admin, registered_at FROM uv_accounts WHERE name = :n",
                        {"n": name})
    return found[0] if found else None


async def delete(player_id: int) -> None:
    await call("SELECT fn_delete_account(:p)", {"p": player_id})
