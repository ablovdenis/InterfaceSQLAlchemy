from sqlalchemy import ForeignKey, UniqueConstraint, CheckConstraint
from sqlalchemy.orm import (mapped_column,
                            Mapped,
                            relationship)

from DataBase.base_model import Base


class CellTypeModel(Base):
  __tablename__: str = 'CellTypes'

  id: Mapped[int] = mapped_column(primary_key=True)
  name: Mapped[str] = mapped_column(unique=True)

  __table_args__ = (
    CheckConstraint('name != \'\''),
  )

  cells = relationship('CellModel', uselist=True, back_populates='type_', passive_deletes=True)

class CellModel(Base):
  __tablename__: str = 'Cells'
  
  id: Mapped[int] = mapped_column(primary_key=True)
  position_: Mapped[int]
  player_id: Mapped[int] = mapped_column(ForeignKey('Players.id', ondelete='CASCADE'))
  type_id: Mapped[int] = mapped_column(ForeignKey('CellTypes.id', ondelete='CASCADE'))
  item_id: Mapped[int | None] = mapped_column(ForeignKey('Items.id', ondelete='SET NULL'))
  count_: Mapped[int | None]

  __table_args__ = (
    CheckConstraint('position_ > 0'),
    CheckConstraint('count_ > 0'),
    UniqueConstraint('position_', 'player_id', 'type_id'),
    CheckConstraint(
      '(item_id is null) = (count_ is null)',
      name='item_id__not_null__EQ__count__no_null'
    )
  )

  player = relationship('PlayerModel', uselist=False, back_populates='cells')
  type_ = relationship('CellTypeModel', uselist=False, back_populates='cells')
  item = relationship('ItemModel', uselist=False, back_populates='cell')
