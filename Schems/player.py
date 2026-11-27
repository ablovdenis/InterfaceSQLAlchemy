from pydantic import BaseModel, ConfigDict

class Player(BaseModel):
  id: int
  name: str
  base_health: int
  base_mana: int
  base_health_regeneration: float
  base_mana_regeneration: float
  
  model_config = ConfigDict(from_attributes=True)
