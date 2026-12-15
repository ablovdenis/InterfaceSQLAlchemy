from typing import get_args

from Infrastructure.DataBase.Repositories.base import Cond, prefix, search
from Schems.catalog import (Boss, BossFilter, DamageField, Document, ItemKind, ItemSearch,
                            Name, Range, SetSearch)

KINDS: dict[ItemKind, str] = {
    "weapon": "base_damage IS NOT NULL",
    "tool": "COALESCE(pickaxe_efficiency, axe_efficiency, hammer_efficiency,"
            " fishing_rod_efficiency) IS NOT NULL",
    "accessory": "is_accessory",
    "armor": "equippable_body_part IS NOT NULL",
    "potion": "id IS NOT NULL AND NOT is_accessory AND equippable_body_part IS NULL",
    "ammo": "ammunition_damage IS NOT NULL",
    "summon": "summons_boss IS NOT NULL",
}


def ranges(items: list[Range]) -> list[Cond]:
    """Имена полей ограничены Literal, поэтому их можно подставлять в SQL."""
    result: list[Cond] = []
    for i, r in enumerate(items):
        for op, name, value in ((">=", f"lo{i}", r.min), ("<=", f"hi{i}", r.max)):
            if r.field in get_args(DamageField):
                sql = ("EXISTS (SELECT 1 FROM jsonb_array_elements(damages) d "
                       f"WHERE (d->>'{r.field}')::float8 {op} :{name})")
            else:
                sql = f"{r.field} {op} :{name}"
            result.append((sql, name, value))
    return result


def documents(view: str) -> str:
    return f"(SELECT to_jsonb(v) - 'id' - 'item_id' - 'set_id' AS data, v.* FROM {view} v) q"


async def items(f: ItemSearch) -> list[Document]:
    conditions: list[Cond] = [
        ("name ILIKE :name", "name", prefix(f.name)),
        ("is_consumable = :cons", "cons", f.is_consumable),
        ("class_name ILIKE :class", "class", prefix(f.class_name)),
        ("ammunition_type ILIKE :ammo", "ammo", prefix(f.ammunition_type)),
        ("CAST(equippable_body_part AS text) = :part", "part", f.body_part),
    ]
    if f.kind:
        conditions.append((f"({KINDS[f.kind]}) = :kind", "kind", True))
    return await search(Document, documents("v_items"), conditions + ranges(f.ranges), "name")


async def armor_sets(f: SetSearch) -> list[Document]:
    return await search(Document, documents("v_armor_sets"), [
        ("name ILIKE :name", "name", prefix(f.name)),
        ("(helmet_name ILIKE :part OR body_name ILIKE :part OR boots_name ILIKE :part)",
         "part", prefix(f.part_name)),
        *ranges(f.ranges)], "name")


async def bosses(f: BossFilter) -> list[Boss]:
    return await search(Boss, "v_bosses", [
        ("name ILIKE :name", "name", prefix(f.name)),
        ("health >= :h1", "h1", f.health_min), ("health <= :h2", "h2", f.health_max),
        ("damage >= :d1", "d1", f.damage_min), ("damage <= :d2", "d2", f.damage_max),
        ("protection >= :p1", "p1", f.protection_min),
        ("protection <= :p2", "p2", f.protection_max)], "name")


async def names(view: str, name: str | None) -> list[Name]:
    return await search(Name, view, [("name ILIKE :name", "name", prefix(name))], "name")
