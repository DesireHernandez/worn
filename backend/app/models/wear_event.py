import uuid
from datetime import date

from sqlalchemy import Date, ForeignKey, UniqueConstraint, text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class WearEvent(Base):
    __tablename__ = "wear_events"

    wear_event_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        server_default=text("gen_random_uuid()"),
    )

    clothing_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("clothing_items.clothing_id", ondelete="CASCADE"),
        nullable=False,
    )

    wear_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    __table_args__ = (
        UniqueConstraint(
            "clothing_id",
            "wear_date",
            name="uq_wear_event_clothing_date",
        ),
    )
