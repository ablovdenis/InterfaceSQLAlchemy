"""Общие обёртки: выполнение SQL и перевод ошибок СУБД в DataBaseError."""
from typing import TypeVar

from pydantic import BaseModel
from sqlalchemy import text
from sqlalchemy.exc import DBAPIError

from Exceptions.Infrastructure.DataBase.errors import DataBaseError
from Infrastructure.DataBase.config import AsyncSessionFabric

M = TypeVar("M", bound=BaseModel)
Cond = tuple[str, str, object]  # (условие с :параметром, имя параметра, значение)


def database_error(error: DBAPIError) -> DataBaseError:
    code: object = getattr(error.orig, "sqlstate", None)
    message: object = getattr(getattr(error.orig, "__cause__", None), "message", None)
    return DataBaseError(code if isinstance(code, str) else "",
                         message if isinstance(message, str) else "")


async def fetch(model: type[M], sql: str, params: dict[str, object]) -> list[M]:
    try:
        async with AsyncSessionFabric() as session:
            result = await session.execute(text(sql), params)
            rows = [model.model_validate(dict(row)) for row in result.mappings()]
            await session.commit()
    except DBAPIError as error:
        raise database_error(error) from error
    return rows


async def call(sql: str, params: dict[str, object]) -> None:
    try:
        async with AsyncSessionFabric() as session:
            await session.execute(text(sql), params)
            await session.commit()
    except DBAPIError as error:
        raise database_error(error) from error


async def call_int(sql: str, params: dict[str, object]) -> int:
    try:
        async with AsyncSessionFabric() as session:
            value: object = (await session.execute(text(sql), params)).scalar_one()
            await session.commit()
    except DBAPIError as error:
        raise database_error(error) from error
    if not isinstance(value, int):
        raise DataBaseError("", "Функция СУБД вернула не число")
    return value


def prefix(value: str | None) -> str | None:
    if not value:
        return None
    return value.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_") + "%"


async def search(model: type[M], source: str, conditions: list[Cond], order: str) -> list[M]:
    used = [c for c in conditions if c[2] is not None]
    where = " AND ".join(c[0] for c in used) or "true"
    return await fetch(model, f"SELECT * FROM {source} WHERE {where} ORDER BY {order}",
                       {c[1]: c[2] for c in used})
