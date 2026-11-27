from sqlalchemy import CheckConstraint, ForeignKey
from sqlalchemy.orm import (mapped_column,
                            Mapped,
                            relationship)

from DataBase.base_model import Base


class BossModel(Base):
  __tablename__: str = 'Bosses'

  id: Mapped[int] = mapped_column(primary_key=True)
  name: Mapped[str] = mapped_column(unique=True)
  health: Mapped[int]
  protection: Mapped[int | None]
  mandatory_preceding_boss_id: Mapped[int | None] = mapped_column(ForeignKey('Bosses.id', ondelete='SET NULL'))

  __table_args__ = (
    CheckConstraint('name != \'\''),
    CheckConstraint('health > 0'),
    CheckConstraint('protection > 0'),
  )

  summon_item = relationship('ItemModel', uselist=False, back_populates='summon_boss', passive_deletes=True)
  battles = relationship('BossBattlesModel', uselist=False, back_populates='boss', passive_deletes='all')