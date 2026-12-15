from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from Infrastructure.DataBase.base_model import Base

if TYPE_CHECKING:
    from Infrastructure.DataBase.Models.ammunition import AmmunitionTypeModel
    from Infrastructure.DataBase.Models.class_ import ClassModel
    from Infrastructure.DataBase.Models.item import ItemModel


class WeaponableModel(Base):
    __tablename__: str = "WeaponableParameters"

    id: Mapped[int] = mapped_column(primary_key=True)
    base_damage: Mapped[int]
    base_critical_hit_chance: Mapped[float | None]
    base_attack_phase: Mapped[int]
    base_mana_cost: Mapped[int | None]
    chance_not_use_ammunition: Mapped[float | None]
    ammunition_type_id: Mapped[int | None] = mapped_column(ForeignKey("AmmunitionTypes.id", ondelete="CASCADE"))
    class_id: Mapped[int | None] = mapped_column(ForeignKey("Classes.id", ondelete="SET NULL"))

    __table_args__ = (
        CheckConstraint("base_damage > 0"),
        CheckConstraint("base_attack_phase > 0"),
        CheckConstraint("base_mana_cost > 0"),
        CheckConstraint("base_critical_hit_chance > 0 AND base_critical_hit_chance < 1"),
        CheckConstraint("chance_not_use_ammunition > 0 AND chance_not_use_ammunition < 1"),
        CheckConstraint("ammunition_type_id IS NOT NULL OR chance_not_use_ammunition IS NULL"),
    )

    ammunition_type: Mapped["AmmunitionTypeModel | None"] = relationship(back_populates="weaponable_parameters")
    class_: Mapped["ClassModel | None"] = relationship(back_populates="weaponable_parameters")
    item: Mapped["ItemModel | None"] = relationship(back_populates="weaponable_parameters", passive_deletes=True)
