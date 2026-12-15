from typing import Literal

from pydantic import BaseModel, JsonValue

EffectField = Literal[
    "absolute_health_bonus", "relative_health_increase", "absolute_mana_bonus",
    "relative_mana_increase", "absolute_health_regeneration_bonus",
    "relative_health_regeneration_increase", "absolute_mana_regeneration_bonus",
    "relative_mana_regeneration_increase", "absolute_protection_bonus",
    "absolute_resistance_bonus", "relative_max_speed_increase",
    "absolute_max_jump_height_bonus", "maximum_number_of_minions_bonus",
    "chance_not_use_ammunition", "mana_usage_reduction", "attack_frequency_increase",
    "critical_hit_chance_increase"]
DamageField = Literal["absolute_damage_bonus", "relative_damage_increase"]
ItemField = Literal[
    "base_damage", "base_critical_hit_chance", "base_attack_phase", "base_mana_cost",
    "weapon_chance_not_use_ammunition", "pickaxe_efficiency", "axe_efficiency",
    "hammer_efficiency", "fishing_rod_efficiency", "ammunition_damage"]
ItemKind = Literal["weapon", "tool", "accessory", "armor", "potion", "ammo", "summon"]


class Range(BaseModel):
    field: ItemField | EffectField | DamageField
    min: float | None = None
    max: float | None = None


class ItemSearch(BaseModel):
    name: str | None = None
    kind: ItemKind | None = None
    is_consumable: bool | None = None
    class_name: str | None = None
    ammunition_type: str | None = None
    body_part: Literal["head", "torso", "legs"] | None = None
    ranges: list[Range] = []


class SetSearch(BaseModel):
    name: str | None = None
    part_name: str | None = None
    ranges: list[Range] = []


class BossFilter(BaseModel):
    name: str | None = None
    health_min: int | None = None
    health_max: int | None = None
    damage_min: int | None = None
    damage_max: int | None = None
    protection_min: int | None = None
    protection_max: int | None = None


class Boss(BaseModel):
    name: str
    health: int
    protection: int | None
    damage: int


class Name(BaseModel):
    name: str


class Document(BaseModel):
    data: dict[str, JsonValue]
