from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from Infrastructure.DataBase.base_model import Base

if TYPE_CHECKING:
    from Infrastructure.DataBase.Models.item import ItemModel
    from Infrastructure.DataBase.Models.weaponable import WeaponableModel


class AmmunitionTypeModel(Base):
    __tablename__: str = "AmmunitionTypes"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(unique=True)

    __table_args__ = (
        CheckConstraint("name <> ''"),
    )

    ammunition_like_parameters: Mapped[list["AmmunitionLikeParameterModel"]] = relationship(back_populates="type", passive_deletes=True)
    weaponable_parameters: Mapped[list["WeaponableModel"]] = relationship(back_populates="ammunition_type", passive_deletes=True)


class AmmunitionLikeParameterModel(Base):
    __tablename__: str = "AmmunitionLikeParameters"

    id: Mapped[int] = mapped_column(primary_key=True)
    base_damage: Mapped[int]
    type_id: Mapped[int] = mapped_column(ForeignKey("AmmunitionTypes.id", ondelete="CASCADE"))

    __table_args__ = (
        CheckConstraint("base_damage > 0"),
    )

    type: Mapped["AmmunitionTypeModel"] = relationship(back_populates="ammunition_like_parameters")
    item: Mapped["ItemModel | None"] = relationship(back_populates="ammunition_like_parameters", passive_deletes=True)
