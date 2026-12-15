from datetime import datetime, timedelta

from pydantic import BaseModel, Field


class Player(BaseModel):
    name: str
    registered_at: datetime
    base_health: int | None
    base_mana: int | None
    base_health_regeneration: float | None
    base_mana_regeneration: float | None
    weapon_name: str | None
    is_admin: bool | None
    command_name: str | None
    full_access: bool

class Cell(BaseModel):
    cell_type: str
    position_: int
    item_name: str | None
    count_: int | None

class Battle(BaseModel):
    boss_name: str
    spawn_time: datetime
    kill_time: datetime
    duration: timedelta
    end_in_victory: bool
    participants: list[str]

class Command(BaseModel):
    name: str

class Summonable(BaseModel):
    boss_name: str

class NameIn(BaseModel):
    name: str = Field(min_length=1, max_length=50)

class AddItem(BaseModel):
    item: str
    count: int = Field(default=1, ge=1, le=999)

class MoveItem(BaseModel):
    to_type: str
    to_position: int

class BattleIn(BaseModel):
    boss: str
    invited: list[str] = []
