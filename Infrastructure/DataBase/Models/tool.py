from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from Infrastructure.DataBase.base_model import Base

if TYPE_CHECKING:
    from Infrastructure.DataBase.Models.item import ItemModel


class ToolLikeModel(Base):
    __tablename__: str = "ToolLikeParameters"

    id: Mapped[int] = mapped_column(primary_key=True)
    pickaxe_efficiency: Mapped[int | None]
    axe_efficiency: Mapped[int | None]
    hammer_efficiency: Mapped[int | None]
    fishing_rod_efficiency: Mapped[int | None]

    __table_args__ = (
        CheckConstraint("pickaxe_efficiency > 0"),
        CheckConstraint("axe_efficiency > 0"),
        CheckConstraint("hammer_efficiency > 0"),
        CheckConstraint("fishing_rod_efficiency > 0"),
    )

    item: Mapped["ItemModel | None"] = relationship(back_populates="tool_like", passive_deletes=True)
