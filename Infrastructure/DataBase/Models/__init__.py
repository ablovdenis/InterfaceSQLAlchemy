# импорт всех моделей нужен, чтобы связи находили друг друга по именам
from . import (ammunition, armor, battle, boss, cell, class_, command, effect, item, player, tool, weaponable)

__all__ = ["ammunition", "armor", "battle", "boss", "cell", "class_", "command", "effect", "item", "player", "tool", "weaponable"]
