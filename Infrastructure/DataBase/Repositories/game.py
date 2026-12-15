from Infrastructure.DataBase.Repositories.base import call, prefix, search
from Schems.filters import BattleFilter, CellFilter, PlayerFilter
from Schems.game import Battle, Cell, Command, Player, Summonable


async def players(me: int, f: PlayerFilter) -> list[Player]:
    return await search(Player, "v_players", [
        ("viewer_id = :me", "me", me),
        ("player_id = :self", "self", me if f.only_me else None),
        ("name ILIKE :name", "name", prefix(f.name)),
        ("command_name ILIKE :cmd", "cmd", prefix(f.command)),
        ("weapon_name ILIKE :weapon", "weapon", prefix(f.weapon)),
        ("registered_at >= :rf", "rf", f.registered_from),
        ("registered_at <= :rt", "rt", f.registered_to),
        ("base_health >= :h1", "h1", f.health_min), ("base_health <= :h2", "h2", f.health_max),
        ("base_mana >= :m1", "m1", f.mana_min), ("base_mana <= :m2", "m2", f.mana_max),
        ("base_health_regeneration >= :hr1", "hr1", f.health_regen_min),
        ("base_health_regeneration <= :hr2", "hr2", f.health_regen_max),
        ("base_mana_regeneration >= :mr1", "mr1", f.mana_regen_min),
        ("base_mana_regeneration <= :mr2", "mr2", f.mana_regen_max),
    ], "name")


async def cells(me: int, f: CellFilter) -> list[Cell]:
    return await search(Cell, "v_cells", [
        ("player_id = :me", "me", me),
        ("cell_type ILIKE :type", "type", prefix(f.cell_type)),
        ("item_name ILIKE :item", "item", prefix(f.item)),
        ("count_ >= :c1", "c1", f.count_min), ("count_ <= :c2", "c2", f.count_max),
    ], "cell_type, position_")


async def battles(f: BattleFilter) -> list[Battle]:
    return await search(Battle, "v_battles", [
        ("boss_name ILIKE :boss", "boss", prefix(f.boss)),
        ("EXISTS (SELECT 1 FROM unnest(participants) n WHERE n ILIKE :who)", "who",
         prefix(f.participant)),
        ("end_in_victory = :win", "win", f.victory),
        ("spawn_time >= :s1", "s1", f.start_from), ("spawn_time <= :s2", "s2", f.start_to),
        ("kill_time >= :e1", "e1", f.end_from), ("kill_time <= :e2", "e2", f.end_to),
        ("duration >= make_interval(secs => :d1)", "d1", f.seconds_min),
        ("duration <= make_interval(secs => :d2)", "d2", f.seconds_max),
    ], "spawn_time DESC")


async def commands(name: str | None) -> list[Command]:
    return await search(Command, "v_commands", [("name ILIKE :name", "name", prefix(name))], "name")


async def summonable(me: int) -> list[Summonable]:
    return await search(Summonable, "v_summonable", [("player_id = :me", "me", me)], "boss_name")


CELL = "fn_cell_id(:p, :t, :pos)"


async def add_item(me: int, cell_type: str, position: int, item: str, count: int) -> None:
    await call(f"SELECT fn_add_item(:p, {CELL}, fn_id('item', :i), :n)",
               {"p": me, "t": cell_type, "pos": position, "i": item, "n": count})


async def delete_item(me: int, cell_type: str, position: int, count: int | None) -> None:
    await call(f"SELECT fn_delete_item(:p, {CELL}, :n)",
               {"p": me, "t": cell_type, "pos": position, "n": count})


async def move_item(me: int, cell_type: str, position: int, to_type: str, to_position: int) -> None:
    await call(f"SELECT fn_move_item(:p, {CELL}, fn_cell_id(:p, :t2, :pos2))",
               {"p": me, "t": cell_type, "pos": position, "t2": to_type, "pos2": to_position})


async def select_weapon(me: int, position: int) -> None:
    await call(f"SELECT fn_select_weapon(:p, fn_cell_id(:p, 'Инвентарь', :pos))",
               {"p": me, "pos": position})


async def create_command(me: int, name: str) -> None:
    await call(f"SELECT fn_create_command(:p, :n)",
               {"p": me, "n": name})


async def join_command(me: int, name: str) -> None:
    await call(f"SELECT fn_join_command(:p, fn_id('command', :n))",
               {"p": me, "n": name})


async def leave_command(me: int) -> None:
    await call(f"SELECT fn_leave_command(:p)",
               {"p": me})


async def start_battle(me: int, boss: str, invited: list[str]) -> None:
    await call(f"SELECT fn_start_battle(:p, fn_id('boss', :b), ARRAY(SELECT fn_id('player', n) FROM unnest(CAST(:i AS varchar[])) n))",
               {"p": me, "b": boss, "i": invited})
