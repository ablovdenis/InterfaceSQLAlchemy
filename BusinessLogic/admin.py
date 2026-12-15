from BusinessLogic.errors import to_business_error
from Exceptions.BusinessLogic.errors import BusinessError
from Exceptions.Infrastructure.DataBase.errors import DataBaseError
from Infrastructure.DataBase.Repositories import admin as repository
from Infrastructure.DataBase.Repositories import game
from Infrastructure.DataBase.Models.ammunition import AmmunitionTypeModel
from Infrastructure.DataBase.Models.armor import ArmorSetModel
from Infrastructure.DataBase.Models.boss import BossModel
from Infrastructure.DataBase.Models.cell import CellTypeModel
from Infrastructure.DataBase.Models.class_ import ClassModel
from Infrastructure.DataBase.Models.item import ItemModel
from Infrastructure.DataBase.Models.player import PlayerModel
from Schems.admin import BossIn, CellTypeIn, ClassIn, ItemIn, SetIn
from Schems.filters import CellFilter
from Schems.game import Cell


async def create_class(data: ClassIn) -> None:
    try:
        await repository.create(ClassModel, data.model_dump())
    except DataBaseError as error:
        raise to_business_error(error) from error


async def change_class(name: str, data: ClassIn) -> None:
    try:
        await repository.change(ClassModel, name, data.model_dump())
    except DataBaseError as error:
        raise to_business_error(error) from error


async def delete_class(name: str) -> None:
    try:
        await repository.remove(ClassModel, name)
    except DataBaseError as error:
        raise to_business_error(error) from error


async def create_cell_type(data: CellTypeIn) -> None:
    try:
        await repository.create(CellTypeModel, data.model_dump())
    except DataBaseError as error:
        raise to_business_error(error) from error


async def change_cell_type(name: str, data: CellTypeIn) -> None:
    try:
        await repository.change(CellTypeModel, name, data.model_dump())
    except DataBaseError as error:
        raise to_business_error(error) from error


async def delete_cell_type(name: str) -> None:
    try:
        await repository.remove(CellTypeModel, name)
    except DataBaseError as error:
        raise to_business_error(error) from error


async def create_boss(data: BossIn) -> None:
    try:
        await repository.create(BossModel, data.model_dump())
    except DataBaseError as error:
        raise to_business_error(error) from error


async def change_boss(name: str, data: BossIn) -> None:
    try:
        await repository.change(BossModel, name, data.model_dump())
    except DataBaseError as error:
        raise to_business_error(error) from error


async def delete_boss(name: str) -> None:
    try:
        await repository.remove(BossModel, name)
    except DataBaseError as error:
        raise to_business_error(error) from error


async def create_ammo_type(data: ClassIn) -> None:
    try:
        await repository.create(AmmunitionTypeModel, data.model_dump())
    except DataBaseError as error:
        raise to_business_error(error) from error


async def change_ammo_type(name: str, data: ClassIn) -> None:
    try:
        await repository.change(AmmunitionTypeModel, name, data.model_dump())
    except DataBaseError as error:
        raise to_business_error(error) from error


async def delete_ammo_type(name: str) -> None:
    try:
        await repository.remove(AmmunitionTypeModel, name)
    except DataBaseError as error:
        raise to_business_error(error) from error


async def create_item(data: ItemIn) -> None:
    try:
        await repository.save_item(None, data)
    except DataBaseError as error:
        raise to_business_error(error) from error


async def change_item(name: str, data: ItemIn) -> None:
    try:
        await repository.save_item(name, data)
    except DataBaseError as error:
        raise to_business_error(error) from error


async def delete_item(name: str) -> None:
    try:
        await repository.remove(ItemModel, name)
    except DataBaseError as error:
        raise to_business_error(error) from error


async def create_set(data: SetIn) -> None:
    try:
        await repository.save_set(None, data)
    except DataBaseError as error:
        raise to_business_error(error) from error


async def change_set(name: str, data: SetIn) -> None:
    try:
        await repository.save_set(name, data)
    except DataBaseError as error:
        raise to_business_error(error) from error


async def delete_set(name: str) -> None:
    try:
        await repository.remove(ArmorSetModel, name)
    except DataBaseError as error:
        raise to_business_error(error) from error


async def cell_types() -> list[CellTypeIn]:
    try:
        return await repository.cell_types()
    except DataBaseError as error:
        raise to_business_error(error) from error


async def delete_player(admin_name: str, name: str) -> None:
    if name == admin_name:
        raise BusinessError("rule", "Свой аккаунт удаляется только с вводом пароля")
    try:
        await repository.remove(PlayerModel, name)
    except DataBaseError as error:
        raise to_business_error(error) from error


async def player_cells(name: str, f: CellFilter) -> list[Cell]:
    try:
        return await game.cells(await repository.player_id(name), f)
    except DataBaseError as error:
        raise to_business_error(error) from error
