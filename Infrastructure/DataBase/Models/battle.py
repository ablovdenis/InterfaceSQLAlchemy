from typing import TYPE_CHECKING
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from Infrastructure.DataBase.base_model import Base

if TYPE_CHECKING:
    from Infrastructure.DataBase.Models.boss import BossModel
    from Infrastructure.DataBase.Models.player import PlayerModel


class BossBattlesModel(Base):
    __tablename__: str = "BossBattles"

    id: Mapped[int] = mapped_column(primary_key=True)
    boss_id: Mapped[int] = mapped_column(ForeignKey("Bosses.id", ondelete="CASCADE"))
    spawn_time: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    kill_time: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    end_in_victory: Mapped[bool]

    boss: Mapped["BossModel"] = relationship(back_populates="battles")
    participants: Mapped[list["ParticipantsInTheBattleModel"]] = relationship(back_populates="battle", passive_deletes="all")


class ParticipantsInTheBattleModel(Base):
    __tablename__: str = "ParticipantsInTheBattle"

    id: Mapped[int] = mapped_column(primary_key=True)
    battle_id: Mapped[int] = mapped_column(ForeignKey("BossBattles.id", ondelete="RESTRICT"))
    player_id: Mapped[int] = mapped_column(ForeignKey("Players.id", ondelete="CASCADE"))

    __table_args__ = (
        UniqueConstraint("battle_id", "player_id"),
    )

    battle: Mapped["BossBattlesModel"] = relationship(back_populates="participants")
    player: Mapped["PlayerModel"] = relationship(back_populates="participants")
