from typing import Annotated

from fastapi import APIRouter, Query

from API.auth import Me
from BusinessLogic import game
from Schems.filters import BattleFilter, CellFilter, PlayerFilter
from Schems.game import (AddItem, Battle, BattleIn, Cell, Command, MoveItem, NameIn, Player,
                         Summonable)

router = APIRouter(prefix="/api")


@router.get("/players")
async def players(me: Me, f: Annotated[PlayerFilter, Query()]) -> list[Player]:
    return await game.players(me.id, f)


@router.get("/cells")
async def cells(me: Me, f: Annotated[CellFilter, Query()]) -> list[Cell]:
    return await game.cells(me.id, f)


@router.get("/battles")
async def battles(me: Me, f: Annotated[BattleFilter, Query()]) -> list[Battle]:
    return await game.battles(f)


@router.get("/commands")
async def commands(me: Me, name: str | None = None) -> list[Command]:
    return await game.commands(name)


@router.get("/summonable")
async def summonable(me: Me) -> list[Summonable]:
    return await game.summonable(me.id)


@router.post("/cells/{cell_type}/{position}/add", status_code=204)
async def add_item(me: Me, cell_type: str, position: int, data: AddItem) -> None:
    await game.add_item(me.id, cell_type, position, data.item, data.count)


@router.delete("/cells/{cell_type}/{position}/item", status_code=204)
async def delete_item(me: Me, cell_type: str, position: int, count: int | None = None) -> None:
    await game.delete_item(me.id, cell_type, position, count)


@router.post("/cells/{cell_type}/{position}/move", status_code=204)
async def move_item(me: Me, cell_type: str, position: int, data: MoveItem) -> None:
    await game.move_item(me.id, cell_type, position, data.to_type, data.to_position)


@router.put("/weapon/{position}", status_code=204)
async def select_weapon(me: Me, position: int) -> None:
    await game.select_weapon(me.id, position)


@router.post("/commands", status_code=204)
async def create_command(me: Me, data: NameIn) -> None:
    await game.create_command(me.id, data.name)


@router.post("/commands/leave", status_code=204)
async def leave_command(me: Me) -> None:
    await game.leave_command(me.id)


@router.post("/commands/{name:path}/join", status_code=204)
async def join_command(me: Me, name: str) -> None:
    await game.join_command(me.id, name)


@router.post("/battles", status_code=204)
async def start_battle(me: Me, data: BattleIn) -> None:
    await game.start_battle(me, data.boss, data.invited)
