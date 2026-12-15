from typing import Annotated

from fastapi import APIRouter, Depends, Query

from API.auth import Me, require_admin
from BusinessLogic import admin
from Schems.admin import BossIn, CellTypeIn, ClassIn, ItemIn, SetIn
from Schems.filters import CellFilter
from Schems.game import Cell

router = APIRouter(prefix="/api/admin", dependencies=[Depends(require_admin)])


@router.post("/classes", status_code=204)
async def create_class(data: ClassIn) -> None:
    await admin.create_class(data)


@router.put("/classes/{name:path}", status_code=204)
async def change_class(name: str, data: ClassIn) -> None:
    await admin.change_class(name, data)


@router.delete("/classes/{name:path}", status_code=204)
async def delete_class(name: str) -> None:
    await admin.delete_class(name)


@router.post("/cell-types", status_code=204)
async def create_cell_type(data: CellTypeIn) -> None:
    await admin.create_cell_type(data)


@router.put("/cell-types/{name:path}", status_code=204)
async def change_cell_type(name: str, data: CellTypeIn) -> None:
    await admin.change_cell_type(name, data)


@router.delete("/cell-types/{name:path}", status_code=204)
async def delete_cell_type(name: str) -> None:
    await admin.delete_cell_type(name)


@router.post("/bosses", status_code=204)
async def create_boss(data: BossIn) -> None:
    await admin.create_boss(data)


@router.put("/bosses/{name:path}", status_code=204)
async def change_boss(name: str, data: BossIn) -> None:
    await admin.change_boss(name, data)


@router.delete("/bosses/{name:path}", status_code=204)
async def delete_boss(name: str) -> None:
    await admin.delete_boss(name)


@router.post("/ammo-types", status_code=204)
async def create_ammo_type(data: ClassIn) -> None:
    await admin.create_ammo_type(data)


@router.put("/ammo-types/{name:path}", status_code=204)
async def change_ammo_type(name: str, data: ClassIn) -> None:
    await admin.change_ammo_type(name, data)


@router.delete("/ammo-types/{name:path}", status_code=204)
async def delete_ammo_type(name: str) -> None:
    await admin.delete_ammo_type(name)


@router.post("/items", status_code=204)
async def create_item(data: ItemIn) -> None:
    await admin.create_item(data)


@router.put("/items/{name:path}", status_code=204)
async def change_item(name: str, data: ItemIn) -> None:
    await admin.change_item(name, data)


@router.delete("/items/{name:path}", status_code=204)
async def delete_item(name: str) -> None:
    await admin.delete_item(name)


@router.post("/armor-sets", status_code=204)
async def create_set(data: SetIn) -> None:
    await admin.create_set(data)


@router.put("/armor-sets/{name:path}", status_code=204)
async def change_set(name: str, data: SetIn) -> None:
    await admin.change_set(name, data)


@router.delete("/armor-sets/{name:path}", status_code=204)
async def delete_set(name: str) -> None:
    await admin.delete_set(name)


@router.get("/cell-types")
async def cell_types() -> list[CellTypeIn]:
    return await admin.cell_types()


@router.delete("/players/{name:path}", status_code=204)
async def delete_player(me: Me, name: str) -> None:
    await admin.delete_player(me.name, name)


@router.get("/players/{name}/cells")
async def player_cells(name: str, f: Annotated[CellFilter, Query()]) -> list[Cell]:
    return await admin.player_cells(name, f)
