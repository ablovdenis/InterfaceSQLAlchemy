from sqlalchemy import CheckConstraint
from sqlalchemy.orm import (mapped_column,
                            Mapped,
                            relationship)

from DataBase.base_model import Base


class ToolLikeModel(Base):
  __tablename__: str = 'ToolLikeParameters'
  
  id: Mapped[int] = mapped_column(primary_key=True)
  pickaxe_efficiency: Mapped[int | None]
  axe_efficiency: Mapped[int | None]
  hammer_efficiency: Mapped[int | None]
  fishing_rod_efficiency: Mapped[int | None]

  __table_args__ = (
    CheckConstraint('pickaxe_efficiency > 0'),
    CheckConstraint('axe_efficiency > 0'),
    CheckConstraint('hammer_efficiency > 0'),
    CheckConstraint('fishing_rod_efficiency > 0'),
  )

  item = relationship('ItemModel', uselist=False, back_populates='tool_like', passive_deletes=True)