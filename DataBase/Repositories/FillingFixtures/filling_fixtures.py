from csv import reader
from datetime import datetime as dati
from typing import TypeVar, Callable
from pathlib import Path

from DataBase.config import AsyncSessionFabric
from DataBase.enumerations import PartOfTheBody


TResultParse = TypeVar('TResultParse')
TypeModel = TypeVar('TypeModel')

PATH_DIR: Path = Path().cwd() / 'Fixtures'

def int_or_None(str: str) -> int | None:
  return None if str == '' else int(str)

def float_or_None(str: str) -> float | None:
  return None if str == '' else float(str)

def str_or_None(str: str) -> str | None:
  return None if str == '' else str

def to_dati(str: str) -> dati:
  return dati.strptime(
    str,
    '%Y-%m-%d %H:%M:%S'
  )

def parse_ammunition_types(args: list[str]) -> dict[str, int | str]:
  id_, name = args
  return {'id': int(id_),
          'name': name}

def parse_bosses(args: list[str]) -> dict[str, int | str | None]:
  id_, name, health, protection, mandatory_preceding_boss_id = args
  return {'id': int(id_),
          'name': name,
          'health': int(health),
          'protection': int_or_None(protection),
          'mandatory_preceding_boss_id': int_or_None(mandatory_preceding_boss_id)}

def parse_cell_types(args: list[str]) -> dict[str, int | str]:
  id_, name = args
  return {'id': int(id_),
          'name': name}

def parse_classes(args: list[str]) -> dict[str, int | str]:
  id_, name = args
  return {'id': int(id_),
          'name': name}

def parse_effects(args: list[str]) -> dict[str, int | float | str | None]:
  id_,\
  absolute_health_bonus, relative_health_increase,\
  absolute_mana_bonus, relative_mana_increase,\
  absolute_health_regeneration_bonus, relative_health_regeneration_increase,\
  absolute_mana_regeneration_bonus, relative_mana_regeneration_increase,\
  absolute_protection_bonus, absolute_resistance_bonus,\
  relative_max_speed_increase, absolute_max_jump_height_bonus,\
  maximum_number_of_minions_bonus, maximum_number_of_sentries_bonus,\
  chance_not_use_ammunition, mana_usage_reduction,\
  attack_frequency_increase, critical_hit_chance_increase,\
  other_effects = args
  return {'id': int(id_),
          'absolute_health_bonus': int_or_None(absolute_health_bonus),
          'relative_health_increase': float_or_None(relative_health_increase),
          'absolute_mana_bonus': int_or_None(absolute_mana_bonus),
          'relative_mana_increase': float_or_None(relative_mana_increase),
          'absolute_health_regeneration_bonus': int_or_None(absolute_health_regeneration_bonus),
          'relative_health_regeneration_increase': float_or_None(relative_health_regeneration_increase),
          'absolute_mana_regeneration_bonus': int_or_None(absolute_mana_regeneration_bonus),
          'relative_mana_regeneration_increase': float_or_None(relative_mana_regeneration_increase),
          'absolute_protection_bonus': int_or_None(absolute_protection_bonus),
          'absolute_resistance_bonus': float_or_None(absolute_resistance_bonus),
          'relative_max_speed_increase': float_or_None(relative_max_speed_increase),
          'absolute_max_jump_height_bonus': int_or_None(absolute_max_jump_height_bonus),
          'maximum_number_of_minions_bonus': int_or_None(maximum_number_of_minions_bonus),
          'maximum_number_of_sentries_bonus': int_or_None(maximum_number_of_sentries_bonus),
          'chance_not_use_ammunition': float_or_None(chance_not_use_ammunition),
          'mana_usage_reduction': float_or_None(mana_usage_reduction),
          'attack_frequency_increase': float_or_None(attack_frequency_increase),
          'critical_hit_chance_increase': float_or_None(critical_hit_chance_increase),
          'other_effects': str_or_None(other_effects)}

def parse_players(args: list[str]) -> dict[str, int | float | str]:
  id_, name, base_health, base_mana,\
  base_health_regeneration, base_mana_regeneration = args
  return {'id': int(id_),
          'name': name,
          'base_health': int(base_health),
          'base_mana': int(base_mana),
          'base_health_regeneration': float(base_health_regeneration),
          'base_mana_regeneration': float(base_mana_regeneration)}

def parse_tool_like_parameters(args: list[str]) -> dict[str, int | None]:
  id_, pickaxe_efficiency, axe_efficiency,\
  hammer_efficiency, fishing_rod_efficiency = args
  return {'id': int(id_),
          'pickaxe_efficiency': int_or_None(pickaxe_efficiency),
          'axe_efficiency': int_or_None(axe_efficiency),
          'hammer_efficiency': int_or_None(hammer_efficiency),
          'fishing_rod_efficiency': int_or_None(fishing_rod_efficiency)}

def parse_ammunition_like_parameters(args: list[str]) -> dict[str, int]:
  id_, base_damage, type_id = args
  return {'id': int(id_),
          'base_damage': int(base_damage),
          'type_id': int(type_id)}

def parse_armor_sets(args: list[str]) -> dict[str, int | str]:
  id_, name, effect_id = args
  return {'id': int(id_),
          'name': name,
          'effect_id': int(effect_id)}

def parse_armor_like_parameters(args: list[str]) -> dict[str, int | PartOfTheBody]:
  id_, equippable_body_part, armor_set_id, effect_id = args
  return {'id': int(id_),
          'equippable_body_part': PartOfTheBody(equippable_body_part),
          'armor_set_id': int(armor_set_id),
          'effect_id': int(effect_id)}

def parse_boss_battles(args: list[str]) -> dict[str, int | dati]:
  id_, boss_id,\
  spawn_time, kill_time = args
  return {'id': int(id_),
          'boss_id': int(boss_id),
          'spawn_time': to_dati(spawn_time),
          'kill_time': to_dati(kill_time)}

def parse_participants_in_the_battle(args: list[str]) -> dict[str, int]:
  id_, battle_id, player_id = args
  return {'id': int(id_),
          'battle_id': int(battle_id),
          'player_id': int(player_id)}

def parse_effect_damages(args: list[str]) -> dict[str, int | float | None]:
  id_, absolute_damage_bonus, relative_damage_increase,\
  class_id, effect_id = args
  return {'id': int(id_),
          'absolute_damage_bonus': int_or_None(absolute_damage_bonus),
          'relative_damage_increase': float_or_None(relative_damage_increase),
          'class_id': int_or_None(class_id),
          'effect_id': int(effect_id)}

def parse_weaponable_parameters(args: list[str]) -> dict[str, int | float | None]:
  id_, base_damage, base_critical_hit_chance,\
  base_attack_phase, base_mana_cost,\
  chance_not_use_ammunition, ammunition_type_id,\
  class_id = args
  return {'id': int(id_),
          'base_damage': int(base_damage),
          'base_critical_hit_chance': float_or_None(base_critical_hit_chance),
          'base_attack_phase': float(base_attack_phase),
          'base_mana_cost': int_or_None(base_mana_cost),
          'chance_not_use_ammunition': float_or_None(chance_not_use_ammunition),
          'ammunition_type_id': int_or_None(ammunition_type_id),
          'class_id': int_or_None(class_id)}

def parse_items(args: list[str]) -> dict[str, int | str | bool | float | None]:
  id_, name, description,\
  is_consumable, is_buildable,\
  weaponable_parameters_id, tool_like_id,\
  accessory_effect_id, armor_like_parameters_id,\
  summon_boss_like_id, ammunition_like_id,\
  effect_causing_id = args
  return {'id': int(id_),
          'name': name,
          'description': str_or_None(description),
          'is_consumable': bool(is_consumable),
          'is_buildable': bool(is_buildable),
          'weaponable_parameters_id': int_or_None(weaponable_parameters_id),
          'tool_like_id': int_or_None(tool_like_id),
          'accessory_effect_id': int_or_None(accessory_effect_id),
          'armor_like_parameters_id': int_or_None(armor_like_parameters_id),
          'summon_boss_like_id': int_or_None(summon_boss_like_id),
          'ammunition_like_id': int_or_None(ammunition_like_id),
          'effect_causing_id': int_or_None(effect_causing_id)}

def parse_cells(args: list[str]) -> dict[str, int | None]:
  id_, position_, player_id,\
  type_id, item_id, count_ = args
  return {'id': int(id_),
          'position_': int(position_),
          'player_id': int(player_id),
          'type_id': int(type_id),
          'item_id': int_or_None(item_id),
          'count_': int_or_None(count_)}

def read_file(path_file: Path, parser: Callable[[list[str]], TResultParse]) -> list[TResultParse]:
  result: list[TResultParse] = []
  with open(path_file, 'r', encoding='utf-8') as f:
    csv_reader = reader(f)
    next(csv_reader)
    for str in csv_reader:
      # print(str)
      result.append(parser(str))
  return result

async def fill(fixture: list[TResultParse], model: type[TypeModel]) -> None:
  async with AsyncSessionFabric() as AsyncSessionLocal:
    for el in fixture:
      new_obj_model: TypeModel = model(**el)
      AsyncSessionLocal.add(new_obj_model)
      await AsyncSessionLocal.flush()
    await AsyncSessionLocal.commit()

async def parse_and_fill(path_file: Path,
                         parser: Callable[[list[str]], TResultParse],
                         model: type[TypeModel]) -> None:
  await fill(read_file(path_file, parser), model)
