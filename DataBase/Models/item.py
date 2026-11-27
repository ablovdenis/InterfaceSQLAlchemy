from sqlalchemy import ForeignKey, CheckConstraint
from sqlalchemy.orm import (mapped_column,
                            Mapped,
                            relationship)

from DataBase.base_model import Base


class ItemModel(Base):
  __tablename__: str = 'Items'
  
  id: Mapped[int] = mapped_column(primary_key=True)
  name: Mapped[str] = mapped_column(unique=True)
  description: Mapped[str | None]
  is_consumable: Mapped[bool]
  is_buildable: Mapped[bool]
  weaponable_parameters_id: Mapped[int | None] = mapped_column(ForeignKey('WeaponableParameters.id', ondelete='CASCADE'), unique=True)
  tool_like_id: Mapped[int | None] = mapped_column(ForeignKey('ToolLikeParameters.id', ondelete='CASCADE'), unique=True)
  accessory_effect_id: Mapped[int | None] = mapped_column(ForeignKey('Effects.id', ondelete='CASCADE'), unique=True)
  armor_like_parameters_id: Mapped[int | None] = mapped_column(ForeignKey('ArmorLikeParameters.id', ondelete='CASCADE'), unique=True)
  summon_boss_like_id: Mapped[int | None] = mapped_column(ForeignKey('Bosses.id', ondelete='CASCADE'), unique=True)
  ammunition_like_id: Mapped[int | None] = mapped_column(ForeignKey('AmmunitionLikeParameters.id', ondelete='CASCADE'), unique=True)
  effect_causing_id: Mapped[int | None] = mapped_column(ForeignKey('Effects.id', ondelete='CASCADE'))
    # Какой эффект вызывает при применении (это зелье/еда, а не аксессуар).

  __table_args__ = (
    CheckConstraint('name != \'\''),
    CheckConstraint('description != \'\''),

    # Ограничение снизу нужно, чтобы предмет относился одновременно только
    # к одной из групп (за исключением "оружия" и "инструмента", т.к.
    # предмет может являться и тем, и другим одновременно):
    CheckConstraint('( (weaponable_parameters_id IS NOT NULL OR tool_like_id IS NOT NULL)::int'
                    '+ (accessory_effect_id IS NOT NULL)::int'
                    '+ (armor_like_parameters_id IS NOT NULL)::int'
                    '+ (summon_boss_like_id IS NOT NULL)::int'
                    '+ (ammunition_like_id IS NOT NULL)::int'
                    '+ (effect_causing_id IS NOT NULL)::int ) = 1',
                    name='item_type_constraint'),
  )

  weaponable_parameters = relationship('WeaponableModel', uselist=False, back_populates='item')
  tool_like = relationship('ToolLikeModel', uselist=False, back_populates='item')
  accessory_effect = relationship('EffectModel', uselist=False, back_populates='item_access', foreign_keys=[accessory_effect_id])
  armor_like_parameters = relationship('ArmorLikeModel', uselist=False, back_populates='item')
  summon_boss = relationship('BossModel', uselist=False, back_populates='summon_item')
  ammunition_like_parameters = relationship('AmmunitionLikeParameterModel', uselist=False, back_populates='item')
  effect_causing = relationship('EffectModel', uselist=False, back_populates='item_buff', foreign_keys=[effect_causing_id])
  cell = relationship('CellModel', uselist=True, back_populates='item', passive_deletes=True)