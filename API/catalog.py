from typing import Annotated

from fastapi import APIRouter, Depends, Query

from API.auth import current_user
from BusinessLogic import catalog
from Schems.catalog import Boss, BossFilter, Document, ItemSearch, Name, SetSearch

router = APIRouter(prefix="/api", dependencies=[Depends(current_user)])


@router.post("/items/search")
async def items(f: ItemSearch) -> list[Document]:
    return await catalog.items(f)


@router.post("/armor-sets/search")
async def armor_sets(f: SetSearch) -> list[Document]:
    return await catalog.armor_sets(f)


@router.get("/bosses")
async def bosses(f: Annotated[BossFilter, Query()]) -> list[Boss]:
    return await catalog.bosses(f)


@router.get("/classes")
async def classes(name: str | None = None) -> list[Name]:
    return await catalog.names("v_classes", name)


@router.get("/ammo-types")
async def ammo_types(name: str | None = None) -> list[Name]:
    return await catalog.names("v_ammunition_types", name)
