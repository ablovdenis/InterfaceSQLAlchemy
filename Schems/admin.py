from typing import Literal

from pydantic import BaseModel, Field


class DamageIn(BaseModel):
    class_name: str | None = None
    absolute_damage_bonus: int | None = None
    relative_damage_increase: float | None = None


class EffectIn(BaseModel):
    absolute_health_bonus: int | None = None
    relative_health_increase: float | None = None
    absolute_mana_bonus: int | None = None
    relative_mana_increase: float | None = None
    absolute_health_regeneration_bonus: int | None = None
    relative_health_regeneration_increase: float | None = None
    absolute_mana_regeneration_bonus: int | None = None
    relative_mana_regeneration_increase: float | None = None
    absolute_protection_bonus: int | None = None
    absolute_resistance_bonus: float | None = None
    relative_max_speed_increase: float | None = None
    absolute_max_jump_height_bonus: int | None = None
    maximum_number_of_minions_bonus: int | None = None
    chance_not_use_ammunition: float | None = None
    mana_usage_reduction: float | None = None
    attack_frequency_increase: float | None = None
    critical_hit_chance_increase: float | None = None
    other_effects: str | None = None
    damages: list[DamageIn] = []


class WeaponIn(BaseModel):
    base_damage: int
    base_attack_phase: int
    base_critical_hit_chance: float | None = None
    base_mana_cost: int | None = None
    chance_not_use_ammunition: float | None = None
    ammunition_type: str | None = None
    class_name: str | None = None


class ToolIn(BaseModel):
    pickaxe_efficiency: int | None = None
    axe_efficiency: int | None = None
    hammer_efficiency: int | None = None
    fishing_rod_efficiency: int | None = None


class AmmoIn(BaseModel):
    base_damage: int
    type: str


class WithEffect(BaseModel):
    effect: EffectIn


class ArmorIn(WithEffect):
    equippable_body_part: Literal["head", "torso", "legs"]


class SummonIn(BaseModel):
    boss: str


class ItemIn(BaseModel):
    name: str = Field(min_length=1)
    description: str | None = None
    is_consumable: bool = False
    weapon: WeaponIn | None = None
    tool: ToolIn | None = None
    ammo: AmmoIn | None = None
    accessory: WithEffect | None = None
    potion: WithEffect | None = None
    armor: ArmorIn | None = None
    summon: SummonIn | None = None


class SetIn(BaseModel):
    name: str = Field(min_length=1)
    helmet: str
    body: str
    boots: str
    effect: EffectIn


class ClassIn(BaseModel):
    name: str = Field(min_length=1)


class CellTypeIn(BaseModel):
    name: str = Field(min_length=1, pattern=r"^[^/]*$", examples=["Мешок пустоты", "Печь защитника"])
    capacity: int = Field(gt=0, le=1000)


class BossIn(BaseModel):
    name: str = Field(min_length=1)
    health: int = Field(gt=0)
    protection: int | None = Field(default=None, gt=0)
    damage: int
