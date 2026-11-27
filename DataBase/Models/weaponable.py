from sqlalchemy import ForeignKey, CheckConstraint
from sqlalchemy.orm import (mapped_column,
                            Mapped,
                            relationship)

from DataBase.base_model import Base


class WeaponableModel(Base):
  __tablename__: str = 'WeaponableParameters'
  
  id: Mapped[int] = mapped_column(primary_key=True)
  base_damage: Mapped[int]
  base_critical_hit_chance: Mapped[float | None]
  base_attack_phase: Mapped[int]
  base_mana_cost: Mapped[int | None]
  chance_not_use_ammunition: Mapped[float | None]
  ammunition_type_id: Mapped[int | None] = mapped_column(ForeignKey('AmmunitionTypes.id', ondelete='SET NULL'))
  class_id: Mapped[int | None] = mapped_column(ForeignKey('Classes.id', ondelete='SET NULL'))

  __table_args__ = (
    CheckConstraint('base_damage > 0'),
    CheckConstraint('base_critical_hit_chance > 0'),
    CheckConstraint('base_attack_phase > 0'),
    CheckConstraint('base_mana_cost > 0'),
    CheckConstraint('chance_not_use_ammunition > 0'),
  )

  ammunition_type = relationship('AmmunitionTypeModel', uselist=False, back_populates='weaponable_parameters')
  class_ = relationship('ClassModel', uselist=False, back_populates='weaponable_parameters')
  item = relationship('ItemModel', uselist=False, back_populates='weaponable_parameters', passive_deletes=True)
