from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, Sequence
from sqlalchemy.orm import Mapped, mapped_column, relationship

from Infrastructure.DataBase.base_model import Base

if TYPE_CHECKING:
    from Infrastructure.DataBase.Models.player import PlayerModel

command_id_seq = Sequence("Command_id_seq")


class CommandModel(Base):
    __tablename__: str = "Commands"

    id: Mapped[int] = mapped_column(
        command_id_seq, server_default=command_id_seq.next_value(), primary_key=True)
    name: Mapped[str] = mapped_column(unique=True)

    __table_args__ = (
        CheckConstraint("name <> ''"),
    )

    players: Mapped[list["PlayerModel"]] = relationship(back_populates="command", passive_deletes="all")
