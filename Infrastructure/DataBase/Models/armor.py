from typing import TYPE_CHECKING

from sqlalchemy.dialects.postgresql import ENUM
from Infrastructure.DataBase.custom_pg_types import PartOfTheBody
from sqlalchemy import CheckConstraint, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from Infrastructure.DataBase.base_model import Base

if TYPE_CHECKING:
    from Infrastructure.DataBase.Models.effect import EffectModel
    from Infrastructure.DataBase.Models.item import ItemModel


class ArmorSetModel(Base):
    __tablename__: str = "ArmorSets"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(unique=True)
    effect_id: Mapped[int] = mapped_column(ForeignKey("Effects.id", ondelete="CASCADE"))
    helmet: Mapped[int] = mapped_column(ForeignKey("ArmorLikeParameters.id"))
    body: Mapped[int] = mapped_column(ForeignKey("ArmorLikeParameters.id"))
    boots: Mapped[int] = mapped_column(ForeignKey("ArmorLikeParameters.id"))

    __table_args__ = (
        CheckConstraint("name <> ''"),
        UniqueConstraint("helmet", "body", "boots", name="unique_set_parts"),
    )

    effect: Mapped["EffectModel"] = relationship(back_populates="armor_sets")
    helmet_part: Mapped["ArmorLikeModel"] = relationship(back_populates="sets_as_helmet", foreign_keys=[helmet])
    body_part: Mapped["ArmorLikeModel"] = relationship(back_populates="sets_as_body", foreign_keys=[body])
    boots_part: Mapped["ArmorLikeModel"] = relationship(back_populates="sets_as_boots", foreign_keys=[boots])


class ArmorLikeModel(Base):
    __tablename__: str = "ArmorLikeParameters"

    id: Mapped[int] = mapped_column(primary_key=True)
    effect_id: Mapped[int] = mapped_column(ForeignKey("Effects.id", ondelete="CASCADE"))
    equippable_body_part: Mapped[PartOfTheBody] = mapped_column(
        ENUM(PartOfTheBody, name="part_of_the_body", create_type=False))

    effect: Mapped["EffectModel"] = relationship(back_populates="armor_like_parameters")
    item: Mapped["ItemModel | None"] = relationship(back_populates="armor_like_parameters", passive_deletes=True)
    sets_as_helmet: Mapped[list["ArmorSetModel"]] = relationship(back_populates="helmet_part", foreign_keys="ArmorSetModel.helmet", passive_deletes="all")
    sets_as_body: Mapped[list["ArmorSetModel"]] = relationship(back_populates="body_part", foreign_keys="ArmorSetModel.body", passive_deletes="all")
    sets_as_boots: Mapped[list["ArmorSetModel"]] = relationship(back_populates="boots_part", foreign_keys="ArmorSetModel.boots", passive_deletes="all")
