from DataBase.Models.player import PlayerModel
from Schems.player import Player
from DataBase.config import AsyncSessionFabric

from sqlalchemy import select


async def get_players() -> list[Player]:
  query = select(PlayerModel)
  async with AsyncSessionFabric() as AsyncSessionLocal:
    players_orm = (await AsyncSessionLocal.execute(query)).scalars().all()
  players = [Player.model_validate(one_player_orm) for one_player_orm in players_orm]
  return players

async def get_players_health_great_199() -> list[Player]:
  query = select(PlayerModel).where(PlayerModel.base_health > 499).limit(10)
  async with AsyncSessionFabric() as AsyncSessionLocal:
    players_orm = (await AsyncSessionLocal.execute(query)).scalars().all()
  players = [Player.model_validate(one_player_orm) for one_player_orm in players_orm]
  return players
