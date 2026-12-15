from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from Infrastructure.DataBase.base_model import Base

if TYPE_CHECKING:
    from Infrastructure.DataBase.Models.battle import BossBattlesModel
    from Infrastructure.DataBase.Models.item import ItemModel


class BossModel(Base):
    __tablename__: str = "Bosses"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(unique=True)
    health: Mapped[int]
    protection: Mapped[int | None]
    damage: Mapped[int]

    __table_args__ = (
        CheckConstraint("name <> ''"),
        CheckConstraint("health > 0"),
        CheckConstraint("protection > 0"),
    )

    summon_item: Mapped["ItemModel | None"] = relationship(back_populates="summon_boss", passive_deletes=True)
    battles: Mapped[list["BossBattlesModel"]] = relationship(back_populates="boss", passive_deletes="all")
