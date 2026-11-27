import asyncio

from DataBase.Models.ammunition import *
from DataBase.Models.armor import *
from DataBase.Models.battle import *
from DataBase.Models.boss import *
from DataBase.Models.cell import *
from DataBase.Models.class_ import *
from DataBase.Models.effect import *
from DataBase.Models.item import *
from DataBase.Models.player import *
from DataBase.Models.tool import *
from DataBase.Models.weaponable import *

from DataBase.Repositories.FillingFixtures.filling_fixtures import *
# from DataBase.Repositories.repository import get_players_health_great_199

async def main() -> None:
  await parse_and_fill(
    PATH_DIR / 'AmmunitionTypes.csv',
    parse_ammunition_types, AmmunitionTypeModel)
  await parse_and_fill(
    PATH_DIR / 'Bosses.csv',
    parse_bosses, BossModel)
  await parse_and_fill(
    PATH_DIR / 'CellTypes.csv',
    parse_cell_types, CellTypeModel)
  await parse_and_fill(
    PATH_DIR / 'Classes.csv',
    parse_classes, ClassModel)
  await parse_and_fill(
    PATH_DIR / 'Effects.csv',
    parse_effects, EffectModel)
  await parse_and_fill(
    PATH_DIR / 'Players.csv',
    parse_players, PlayerModel)
  await parse_and_fill(
    PATH_DIR / 'ToolLikeParameters.csv',
    parse_tool_like_parameters, ToolLikeModel)
  await parse_and_fill(
    PATH_DIR / 'AmmunitionLikeParameters.csv',
    parse_ammunition_like_parameters, AmmunitionLikeParameterModel)
  await parse_and_fill(
    PATH_DIR / 'ArmorSets.csv',
    parse_armor_sets, ArmorSetModel)
  await parse_and_fill(
    PATH_DIR / 'ArmorLikeParameters.csv',
    parse_armor_like_parameters, ArmorLikeModel)
  await parse_and_fill(
    PATH_DIR / 'BossBattles.csv',
    parse_boss_battles, BossBattlesModel)
  await parse_and_fill(
    PATH_DIR / 'ParticipantsInTheBattle.csv',
    parse_participants_in_the_battle, ParticipantsInTheBattleModel)
  await parse_and_fill(
    PATH_DIR / 'EffectDamages.csv',
    parse_effect_damages, EffectDamageModel)
  await parse_and_fill(
    PATH_DIR / 'WeaponableParameters.csv',
    parse_weaponable_parameters, WeaponableModel)
  await parse_and_fill(
    PATH_DIR / 'Items.csv',
    parse_items, ItemModel)
  await parse_and_fill(
    PATH_DIR / 'Cells.csv',
    parse_cells, CellModel)
asyncio.run(main())
