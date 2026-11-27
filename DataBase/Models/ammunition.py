from sqlalchemy import ForeignKey, CheckConstraint
from sqlalchemy.orm import (mapped_column,
                            Mapped,
                            relationship)

from DataBase.base_model import Base


class AmmunitionTypeModel(Base):
  __tablename__: str = 'AmmunitionTypes'

  id: Mapped[int] = mapped_column(primary_key=True)
  name: Mapped[str] = mapped_column(unique=True)

  __table_args__ = (
    CheckConstraint('name != \'\''),
  )

  ammunition_like_parameters = relationship('AmmunitionLikeParameterModel', uselist=True, back_populates='type', passive_deletes=True)
  weaponable_parameters = relationship('WeaponableModel', uselist=True, back_populates='ammunition_type', passive_deletes=True)

class AmmunitionLikeParameterModel(Base):
  __tablename__: str = 'AmmunitionLikeParameters'
  
  id: Mapped[int] = mapped_column(primary_key=True)
  base_damage: Mapped[int]
  type_id: Mapped[int] = mapped_column(ForeignKey('AmmunitionTypes.id', ondelete='CASCADE'))

  __table_args__ = (
    CheckConstraint('base_damage > 0'),
  )

  type = relationship('AmmunitionTypeModel', uselist=False, back_populates='ammunition_like_parameters')
  item = relationship('ItemModel', uselist=False, back_populates='ammunition_like_parameters', passive_deletes=True)
