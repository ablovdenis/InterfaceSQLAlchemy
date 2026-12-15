from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from Infrastructure.DataBase.base_model import Base

if TYPE_CHECKING:
    from Infrastructure.DataBase.Models.ammunition import AmmunitionLikeParameterModel
    from Infrastructure.DataBase.Models.armor import ArmorLikeModel
    from Infrastructure.DataBase.Models.boss import BossModel
    from Infrastructure.DataBase.Models.cell import CellModel
    from Infrastructure.DataBase.Models.effect import EffectModel
    from Infrastructure.DataBase.Models.tool import ToolLikeModel
    from Infrastructure.DataBase.Models.weaponable import WeaponableModel


class ItemModel(Base):
    __tablename__: str = "Items"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(unique=True)
    description: Mapped[str | None]
    is_consumable: Mapped[bool]
    weaponable_parameters_id: Mapped[int | None] = mapped_column(ForeignKey("WeaponableParameters.id", ondelete="CASCADE"), unique=True)
    tool_like_id: Mapped[int | None] = mapped_column(ForeignKey("ToolLikeParameters.id", ondelete="CASCADE"), unique=True)
    accessory_effect_id: Mapped[int | None] = mapped_column(ForeignKey("Effects.id", ondelete="CASCADE"), unique=True)
    armor_like_parameters_id: Mapped[int | None] = mapped_column(ForeignKey("ArmorLikeParameters.id", ondelete="CASCADE"), unique=True)
    summon_boss_like_id: Mapped[int | None] = mapped_column(ForeignKey("Bosses.id", ondelete="CASCADE"), unique=True)
    ammunition_like_id: Mapped[int | None] = mapped_column(ForeignKey("AmmunitionLikeParameters.id", ondelete="CASCADE"), unique=True)
    effect_causing_id: Mapped[int | None] = mapped_column(ForeignKey("Effects.id", ondelete="CASCADE"), unique=True)

    __table_args__ = (
        CheckConstraint("name <> ''"),
        CheckConstraint("description <> ''"),
        CheckConstraint(
            "((weaponable_parameters_id IS NOT NULL OR tool_like_id IS NOT NULL)::int"
            " + (accessory_effect_id IS NOT NULL)::int"
            " + (armor_like_parameters_id IS NOT NULL)::int"
            " + (summon_boss_like_id IS NOT NULL)::int"
            " + (ammunition_like_id IS NOT NULL)::int"
            " + (effect_causing_id IS NOT NULL)::int"
            ") = 1", name="item_type_constraint"),
        CheckConstraint(
            "NOT is_consumable OR summon_boss_like_id IS NOT NULL"
            " OR ammunition_like_id IS NOT NULL OR effect_causing_id IS NOT NULL",
            name="weapons_and_tools_and_armor_and_accessories_are_not_consumable"),
    )

    weaponable_parameters: Mapped["WeaponableModel | None"] = relationship(back_populates="item")
    tool_like: Mapped["ToolLikeModel | None"] = relationship(back_populates="item")
    accessory_effect: Mapped["EffectModel | None"] = relationship(back_populates="item_access", foreign_keys=[accessory_effect_id])
    armor_like_parameters: Mapped["ArmorLikeModel | None"] = relationship(back_populates="item")
    summon_boss: Mapped["BossModel | None"] = relationship(back_populates="summon_item")
    ammunition_like_parameters: Mapped["AmmunitionLikeParameterModel | None"] = relationship(back_populates="item")
    effect_causing: Mapped["EffectModel | None"] = relationship(back_populates="item_buff", foreign_keys=[effect_causing_id])
    cells: Mapped[list["CellModel"]] = relationship(back_populates="item", passive_deletes=True)
