from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from Infrastructure.DataBase.base_model import Base

if TYPE_CHECKING:
    from Infrastructure.DataBase.Models.item import ItemModel
    from Infrastructure.DataBase.Models.player import PlayerModel


class CellTypeModel(Base):
    __tablename__: str = "CellTypes"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(unique=True)
    capacity: Mapped[int]

    __table_args__ = (
        CheckConstraint("name <> ''"),
        CheckConstraint("capacity > 0"),
    )

    cells: Mapped[list["CellModel"]] = relationship(back_populates="type_", passive_deletes=True)


class CellModel(Base):
    __tablename__: str = "Cells"

    id: Mapped[int] = mapped_column(primary_key=True)
    position_: Mapped[int]
    player_id: Mapped[int] = mapped_column(ForeignKey("Players.id", ondelete="CASCADE"))
    type_id: Mapped[int] = mapped_column(ForeignKey("CellTypes.id", ondelete="CASCADE"))
    item_id: Mapped[int | None] = mapped_column(ForeignKey("Items.id", ondelete="SET NULL"))
    count_: Mapped[int | None]

    __table_args__ = (
        UniqueConstraint("position_", "player_id", "type_id"),
        CheckConstraint("position_ > 0"),
        CheckConstraint("count_ > 0"),
        CheckConstraint("(item_id IS NULL) = (count_ IS NULL)",
                        name="item_id__not_null__eq__count__no_null"),
    )

    player: Mapped["PlayerModel"] = relationship(back_populates="cells", foreign_keys=[player_id])
    type_: Mapped["CellTypeModel"] = relationship(back_populates="cells")
    item: Mapped["ItemModel | None"] = relationship(back_populates="cells")
