from sqlalchemy import CheckConstraint
from sqlalchemy.orm import (mapped_column,
                            Mapped,
                            relationship)

from DataBase.base_model import Base


class PlayerModel(Base):
  __tablename__: str = 'Players'
  
  id: Mapped[int] = mapped_column(primary_key=True)
  name: Mapped[str] = mapped_column(unique=True)
  base_health: Mapped[int]
  base_mana: Mapped[int]
  base_health_regeneration: Mapped[float]
  base_mana_regeneration: Mapped[float]

  __table_args__ = (
    CheckConstraint('name != \'\''),
    CheckConstraint('base_health > 0'),
    CheckConstraint('base_mana > 0'),
    CheckConstraint('base_health_regeneration > 0'),
    CheckConstraint('base_mana_regeneration > 0'),
  )

  cells = relationship('CellModel', uselist=True, back_populates='player', passive_deletes=True)
  participants = relationship('ParticipantsInTheBattleModel', uselist=True, back_populates='player', passive_deletes='all')
