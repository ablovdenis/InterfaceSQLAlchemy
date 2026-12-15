from pydantic import BaseModel, ConfigDict
from datetime import datetime as dati


class Player(BaseModel):
  id: int
  name: str
  base_health: int
  base_mana: int
  base_health_regeneration: float
  base_mana_regeneration: float
  password_hash: str
  registered_at: dati
  is_admin: bool
  command_id: int | None
  weapons_used: int | None
  
  model_config = ConfigDict(from_attributes=True)
