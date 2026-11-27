from sqlalchemy import CheckConstraint
from sqlalchemy.orm import (mapped_column,
                            Mapped,
                            relationship)

from DataBase.base_model import Base


class ClassModel(Base):
  __tablename__: str = 'Classes'
  
  id: Mapped[int] = mapped_column(primary_key=True)
  name: Mapped[str] = mapped_column(unique=True)

  __table_args__ = (
    CheckConstraint('name != \'\''),
  )

  effect_damages = relationship('EffectDamageModel', uselist=True, back_populates='class_', passive_deletes=True)
  weaponable_parameters = relationship('WeaponableModel', uselist=True, back_populates='class_', passive_deletes=True)