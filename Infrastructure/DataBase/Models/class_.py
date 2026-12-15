from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from Infrastructure.DataBase.base_model import Base

if TYPE_CHECKING:
    from Infrastructure.DataBase.Models.effect import EffectDamageModel
    from Infrastructure.DataBase.Models.weaponable import WeaponableModel


class ClassModel(Base):
    __tablename__: str = "Classes"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(unique=True)

    __table_args__ = (
        CheckConstraint("name <> ''"),
    )

    effect_damages: Mapped[list["EffectDamageModel"]] = relationship(back_populates="class_", passive_deletes=True)
    weaponable_parameters: Mapped[list["WeaponableModel"]] = relationship(back_populates="class_", passive_deletes=True)
