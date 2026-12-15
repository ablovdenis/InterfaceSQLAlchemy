from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from Infrastructure.DataBase.base_model import Base

if TYPE_CHECKING:
    from Infrastructure.DataBase.Models.armor import ArmorLikeModel, ArmorSetModel
    from Infrastructure.DataBase.Models.class_ import ClassModel
    from Infrastructure.DataBase.Models.item import ItemModel


class EffectModel(Base):
    __tablename__: str = "Effects"

    id: Mapped[int] = mapped_column(primary_key=True)
    absolute_health_bonus: Mapped[int | None]
    absolute_mana_bonus: Mapped[int | None]
    absolute_health_regeneration_bonus: Mapped[int | None]
    absolute_mana_regeneration_bonus: Mapped[int | None]
    absolute_protection_bonus: Mapped[int | None]
    absolute_max_jump_height_bonus: Mapped[int | None]
    maximum_number_of_minions_bonus: Mapped[int | None]
    relative_health_increase: Mapped[float | None]
    relative_mana_increase: Mapped[float | None]
    relative_health_regeneration_increase: Mapped[float | None]
    relative_mana_regeneration_increase: Mapped[float | None]
    absolute_resistance_bonus: Mapped[float | None]
    relative_max_speed_increase: Mapped[float | None]
    attack_frequency_increase: Mapped[float | None]
    critical_hit_chance_increase: Mapped[float | None]
    chance_not_use_ammunition: Mapped[float | None]
    mana_usage_reduction: Mapped[float | None]
    other_effects: Mapped[str | None]

    __table_args__ = (
        CheckConstraint("absolute_health_bonus > 0"),
        CheckConstraint("absolute_mana_bonus > 0"),
        CheckConstraint("absolute_health_regeneration_bonus > 0"),
        CheckConstraint("absolute_mana_regeneration_bonus > 0"),
        CheckConstraint("absolute_protection_bonus > 0"),
        CheckConstraint("absolute_max_jump_height_bonus > 0"),
        CheckConstraint("maximum_number_of_minions_bonus > 0"),
        CheckConstraint("relative_health_increase > 0"),
        CheckConstraint("relative_mana_increase > 0"),
        CheckConstraint("relative_health_regeneration_increase > 0"),
        CheckConstraint("relative_mana_regeneration_increase > 0"),
        CheckConstraint("absolute_resistance_bonus > 0"),
        CheckConstraint("relative_max_speed_increase > 0"),
        CheckConstraint("attack_frequency_increase > 0"),
        CheckConstraint("critical_hit_chance_increase > 0"),
        CheckConstraint("chance_not_use_ammunition > 0 AND chance_not_use_ammunition < 1"),
        CheckConstraint("mana_usage_reduction > 0 AND mana_usage_reduction < 1"),
        CheckConstraint("other_effects <> ''"),
    )

    effect_damages: Mapped[list["EffectDamageModel"]] = relationship(back_populates="effect", passive_deletes=True)
    item_access: Mapped["ItemModel | None"] = relationship(back_populates="accessory_effect", foreign_keys="ItemModel.accessory_effect_id", passive_deletes=True)
    item_buff: Mapped["ItemModel | None"] = relationship(back_populates="effect_causing", foreign_keys="ItemModel.effect_causing_id", passive_deletes=True)
    armor_like_parameters: Mapped[list["ArmorLikeModel"]] = relationship(back_populates="effect", passive_deletes=True)
    armor_sets: Mapped[list["ArmorSetModel"]] = relationship(back_populates="effect", passive_deletes=True)


class EffectDamageModel(Base):
    __tablename__: str = "EffectDamages"

    id: Mapped[int] = mapped_column(primary_key=True)
    absolute_damage_bonus: Mapped[int | None]
    relative_damage_increase: Mapped[float | None]
    class_id: Mapped[int | None] = mapped_column(ForeignKey("Classes.id", ondelete="SET NULL"))
    effect_id: Mapped[int] = mapped_column(ForeignKey("Effects.id", ondelete="CASCADE"))

    __table_args__ = (
        UniqueConstraint("effect_id", "class_id"),
        CheckConstraint("absolute_damage_bonus > 0"),
        CheckConstraint("relative_damage_increase > 0"),
        CheckConstraint("absolute_damage_bonus IS NOT NULL OR relative_damage_increase IS NOT NULL",
                        name="should_increase_or_bonus_damage"),
    )

    effect: Mapped["EffectModel"] = relationship(back_populates="effect_damages")
    class_: Mapped["ClassModel | None"] = relationship(back_populates="effect_damages")
