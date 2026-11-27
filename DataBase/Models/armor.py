from DataBase.enumerations import PartOfTheBody

from sqlalchemy import ForeignKey, CheckConstraint, UniqueConstraint
from sqlalchemy.dialects.postgresql import ENUM
from sqlalchemy.orm import (mapped_column,
                            Mapped,
                            relationship)

from DataBase.base_model import Base


class ArmorSetModel(Base):
  __tablename__: str = 'ArmorSets'
  
  id: Mapped[int] = mapped_column(primary_key=True)
  name: Mapped[str] = mapped_column(unique=True)
  effect_id: Mapped[int] = mapped_column(ForeignKey('Effects.id', ondelete='CASCADE'))

  __table_args__ = (
    CheckConstraint('name != \'\''),
  )

  effect = relationship('EffectModel', uselist=False, back_populates='armor_set')
  armor_like_parameters = relationship('ArmorLikeModel', uselist=True, back_populates='armor_set', passive_deletes=True)

class ArmorLikeModel(Base):
  __tablename__: str = 'ArmorLikeParameters'
  
  id: Mapped[int] = mapped_column(primary_key=True)
  equippable_body_part: Mapped[PartOfTheBody] = mapped_column(ENUM(PartOfTheBody, name='part_of_the_body', create_type=False))
  armor_set_id: Mapped[int] = mapped_column(ForeignKey('ArmorSets.id', ondelete='CASCADE'))
  effect_id: Mapped[int] = mapped_column(ForeignKey('Effects.id', ondelete='CASCADE'))

  __table_args__ = (
    UniqueConstraint('equippable_body_part', 'armor_set_id'),
  )

  armor_set = relationship('ArmorSetModel', uselist=False, back_populates='armor_like_parameters')
  effect = relationship('EffectModel', uselist=False, back_populates='armor_like_parameters')
  item = relationship('ItemModel', uselist=False, back_populates='armor_like_parameters', passive_deletes=True)
