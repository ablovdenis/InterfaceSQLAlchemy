from typing import TYPE_CHECKING
from datetime import datetime

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from Infrastructure.DataBase.base_model import Base

if TYPE_CHECKING:
    from Infrastructure.DataBase.Models.battle import ParticipantsInTheBattleModel
    from Infrastructure.DataBase.Models.cell import CellModel
    from Infrastructure.DataBase.Models.command import CommandModel


class PlayerModel(Base):
    __tablename__: str = "Players"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(unique=True)
    base_health: Mapped[int]
    base_mana: Mapped[int]
    base_health_regeneration: Mapped[float]
    base_mana_regeneration: Mapped[float]
    password_hash: Mapped[str]
    registered_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    is_admin: Mapped[bool]
    command_id: Mapped[int | None] = mapped_column(ForeignKey("Commands.id", ondelete="RESTRICT"))
    # Players и Cells ссылаются друг на друга, поэтому use_alter
    weapons_used: Mapped[int | None] = mapped_column(
        ForeignKey("Cells.id", ondelete="RESTRICT", use_alter=True, name="Players_weapons_used_fkey"))

    __table_args__ = (
        CheckConstraint("name <> ''"),
        CheckConstraint("base_health > 0"),
        CheckConstraint("base_mana > 0"),
        CheckConstraint("base_health_regeneration > 0"),
        CheckConstraint("base_mana_regeneration > 0"),
    )

    command: Mapped["CommandModel | None"] = relationship(back_populates="players")
    cells: Mapped[list["CellModel"]] = relationship(back_populates="player", foreign_keys="CellModel.player_id", passive_deletes=True)
    weapon_cell: Mapped["CellModel | None"] = relationship(foreign_keys=[weapons_used], post_update=True)
    participants: Mapped[list["ParticipantsInTheBattleModel"]] = relationship(back_populates="player", passive_deletes=True)
