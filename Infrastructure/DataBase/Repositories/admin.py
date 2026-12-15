"""Операции админа: им разрешено работать с базовыми таблицами напрямую."""
from pydantic import BaseModel
from sqlalchemy import delete, insert, update
from sqlalchemy.exc import DBAPIError

from Exceptions.Infrastructure.DataBase.errors import DataBaseError
from Infrastructure.DataBase.config import AsyncSessionFabric
from Infrastructure.DataBase.Models.ammunition import AmmunitionTypeModel
from Infrastructure.DataBase.Models.armor import ArmorSetModel
from Infrastructure.DataBase.Models.boss import BossModel
from Infrastructure.DataBase.Models.cell import CellTypeModel
from Infrastructure.DataBase.Models.class_ import ClassModel
from Infrastructure.DataBase.Models.item import ItemModel
from Infrastructure.DataBase.Models.player import PlayerModel
from Infrastructure.DataBase.Repositories.base import call, database_error, fetch
from Schems.admin import CellTypeIn, ItemIn, SetIn

class Id(BaseModel):
    id: int


Model = (type[BossModel] | type[ClassModel] | type[CellTypeModel] | type[AmmunitionTypeModel]
         | type[ItemModel] | type[ArmorSetModel] | type[PlayerModel])
NOT_FOUND = DataBaseError("TR001", "Запись не найдена")


async def cell_types() -> list[CellTypeIn]:
    return await fetch(CellTypeIn, 'SELECT name, capacity FROM "CellTypes" ORDER BY name', {})


async def player_id(name: str) -> int:
    found = await fetch(Id, "SELECT fn_id('player', :n) AS id", {"n": name})
    return found[0].id


async def create(model: Model, values: dict[str, object]) -> None:
    try:
        async with AsyncSessionFabric() as session:
            await session.execute(insert(model).values(values))
            await session.commit()
    except DBAPIError as error:
        raise database_error(error) from error


async def change(model: Model, name: str, values: dict[str, object]) -> None:
    try:
        async with AsyncSessionFabric() as session:
            found = (await session.execute(update(model).where(model.name == name)
                     .values(values).returning(model.id))).scalar_one_or_none()
            await session.commit()
    except DBAPIError as error:
        raise database_error(error) from error
    if found is None:
        raise NOT_FOUND


async def remove(model: Model, name: str) -> None:
    try:
        async with AsyncSessionFabric() as session:
            found = (await session.execute(delete(model).where(model.name == name)
                     .returning(model.id))).scalar_one_or_none()
            await session.commit()
    except DBAPIError as error:
        raise database_error(error) from error
    if found is None:
        raise NOT_FOUND


async def save_item(old: str | None, data: ItemIn) -> None:
    await call("SELECT fn_admin_save_item_named(:old, CAST(:p AS jsonb))",
               {"old": old, "p": data.model_dump_json(exclude_none=True)})


async def save_set(old: str | None, data: SetIn) -> None:
    await call("SELECT fn_admin_save_set(CASE WHEN CAST(:old AS varchar) IS NOT NULL"
               " THEN fn_id('set', :old) END, :n, fn_id('item', :h), fn_id('item', :b),"
               " fn_id('item', :f), fn_effect_ids(CAST(:e AS jsonb)))",
               {"old": old, "n": data.name, "h": data.helmet, "b": data.body,
                "f": data.boots, "e": data.effect.model_dump_json(exclude_none=True)})
