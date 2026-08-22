import uuid
from datetime import date

from sqlalchemy import (
    CheckConstraint,
    Date,
    Enum,
    ForeignKey,
    Numeric,
    String,
    text,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base
from app.models.enums import ClothingCategory, OwnershipStatus


class ClothingItem(Base):
    __tablename__ = "clothing_items"

    clothing_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        server_default=text("gen_random_uuid()"),
    )

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.user_id", ondelete="CASCADE"),
        nullable=False,
    )

    name: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    category: Mapped[ClothingCategory] = mapped_column(
        Enum(
            ClothingCategory,
            name="clothing_category",
            native_enum=True,
            values_callable=lambda enum_class: [member.value for member in enum_class],
        ),
        nullable=False,
    )

    brand: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    item_value: Mapped[float] = mapped_column(
        Numeric(10, 2),
        nullable=False,
    )

    purchase_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    color: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )

    size: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
    )

    ownership_status: Mapped[OwnershipStatus] = mapped_column(
        Enum(
            OwnershipStatus,
            name="ownership_status",
            native_enum=True,
            values_callable=lambda enum_class: [member.value for member in enum_class],
        ),
        nullable=False,
        default=OwnershipStatus.OWNED,
    )

    ownership_end_date: Mapped[date | None] = mapped_column(
        Date,
        nullable=True,
    )

    ownership_end_reason: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    __table_args__ = (
        CheckConstraint(
            "item_value >= 0",
            name="ck_clothing_item_value_nonnegative",
        ),
        CheckConstraint(
            """
            (
                ownership_status = 'Owned'
                AND ownership_end_date IS NULL
            )
            OR
            (
                ownership_status = 'No Longer Owned'
                AND ownership_end_date IS NOT NULL
            )
            """,
            name="ck_ownership_status_end_date",
        ),
    )
