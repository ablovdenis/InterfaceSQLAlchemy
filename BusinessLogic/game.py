from BusinessLogic import notifications
from BusinessLogic.errors import to_business_error
from Exceptions.Infrastructure.DataBase.errors import DataBaseError
from Infrastructure.DataBase.Repositories import game as repository
from Schems.auth import User
from Schems.filters import BattleFilter, CellFilter, PlayerFilter
from Schems.game import Battle, Cell, Command, Player, Summonable


async def players(me: int, f: PlayerFilter) -> list[Player]:
    try:
        return await repository.players(me, f)
    except DataBaseError as error:
        raise to_business_error(error) from error


async def cells(me: int, f: CellFilter) -> list[Cell]:
    try:
        return await repository.cells(me, f)
    except DataBaseError as error:
        raise to_business_error(error) from error


async def battles(f: BattleFilter) -> list[Battle]:
    try:
        return await repository.battles(f)
    except DataBaseError as error:
        raise to_business_error(error) from error


async def commands(name: str | None) -> list[Command]:
    try:
        return await repository.commands(name)
    except DataBaseError as error:
        raise to_business_error(error) from error


async def summonable(me: int) -> list[Summonable]:
    try:
        return await repository.summonable(me)
    except DataBaseError as error:
        raise to_business_error(error) from error


async def add_item(me: int, cell_type: str, position: int, item: str, count: int) -> None:
    try:
        await repository.add_item(me, cell_type, position, item, count)
    except DataBaseError as error:
        raise to_business_error(error) from error


async def delete_item(me: int, cell_type: str, position: int, count: int | None) -> None:
    try:
        await repository.delete_item(me, cell_type, position, count)
    except DataBaseError as error:
        raise to_business_error(error) from error


async def move_item(me: int, cell_type: str, position: int, to_type: str, to_position: int) -> None:
    try:
        await repository.move_item(me, cell_type, position, to_type, to_position)
    except DataBaseError as error:
        raise to_business_error(error) from error


async def select_weapon(me: int, position: int) -> None:
    try:
        await repository.select_weapon(me, position)
    except DataBaseError as error:
        raise to_business_error(error) from error


async def create_command(me: int, name: str) -> None:
    try:
        await repository.create_command(me, name)
    except DataBaseError as error:
        raise to_business_error(error) from error


async def join_command(me: int, name: str) -> None:
    try:
        await repository.join_command(me, name)
    except DataBaseError as error:
        raise to_business_error(error) from error


async def leave_command(me: int) -> None:
    try:
        await repository.leave_command(me)
    except DataBaseError as error:
        raise to_business_error(error) from error


async def start_battle(me: User, boss: str, invited: list[str]) -> None:
    try:
        await repository.start_battle(me.id, boss, invited)
    except DataBaseError as error:
        raise to_business_error(error) from error
    # сюда доходим только после фиксации транзакции
    for name in set(invited) - {me.name}:
        notifications.deliver(name, boss)
