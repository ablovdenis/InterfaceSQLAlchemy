from datetime import datetime as dati

from sqlalchemy import ForeignKey, DateTime
from sqlalchemy.orm import (mapped_column,
                            Mapped,
                            relationship)

from DataBase.base_model import Base


class BossBattlesModel(Base):
  __tablename__: str = 'BossBattles'
  
  id: Mapped[int] = mapped_column(primary_key=True)
  boss_id: Mapped[int] = mapped_column(ForeignKey('Bosses.id', ondelete='RESTRICT'))
  spawn_time: Mapped[dati] = mapped_column(DateTime(timezone=False))
  kill_time: Mapped[dati] = mapped_column(DateTime(timezone=False))

  boss = relationship('BossModel', uselist=False, back_populates='battles')
  participants = relationship('ParticipantsInTheBattleModel', uselist=True, back_populates='battle', passive_deletes='all')

class ParticipantsInTheBattleModel(Base):
  __tablename__: str = 'ParticipantsInTheBattle'
  
  id: Mapped[int] = mapped_column(primary_key=True)
  battle_id: Mapped[int] = mapped_column(ForeignKey('BossBattles.id', ondelete='RESTRICT'))
  player_id: Mapped[int] = mapped_column(ForeignKey('Players.id', ondelete='RESTRICT'))

  battle = relationship('BossBattlesModel', uselist=False, back_populates='participants')
  player = relationship('PlayerModel', uselist=False, back_populates='participants')
