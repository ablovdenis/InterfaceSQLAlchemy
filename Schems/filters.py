from datetime import datetime

from pydantic import BaseModel


class PlayerFilter(BaseModel):
    name: str | None = None
    command: str | None = None
    weapon: str | None = None
    registered_from: datetime | None = None
    registered_to: datetime | None = None
    health_min: int | None = None
    health_max: int | None = None
    mana_min: int | None = None
    mana_max: int | None = None
    health_regen_min: float | None = None
    health_regen_max: float | None = None
    mana_regen_min: float | None = None
    mana_regen_max: float | None = None
    only_me: bool = False


class CellFilter(BaseModel):
    cell_type: str | None = None
    item: str | None = None
    count_min: int | None = None
    count_max: int | None = None


class BattleFilter(BaseModel):
    boss: str | None = None
    participant: str | None = None
    victory: bool | None = None
    start_from: datetime | None = None
    start_to: datetime | None = None
    end_from: datetime | None = None
    end_to: datetime | None = None
    seconds_min: float | None = None
    seconds_max: float | None = None
