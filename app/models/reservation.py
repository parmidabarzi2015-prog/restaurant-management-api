import uuid
from datetime import date, time
from enum import Enum

from sqlalchemy import (
    ForeignKey,
    Uuid,
    Date,
    Time,
    Integer,
    Enum as SQLAlchemyEnum,
    CheckConstraint
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class ReservationStatus(str, Enum):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    CANCELLED = "cancelled"
    COMPLETED = "completed"


class Reservation(Base):
    __tablename__ = "reservations"

    __table_args__ = (
        CheckConstraint(
            "party_size > 0",
            name="check_party_size_positive"
        ),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    user_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id"),
        nullable=False
    )

    table_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("tables.id"),
        nullable=False
    )

    reservation_date: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )

    reservation_time: Mapped[time] = mapped_column(
        Time,
        nullable=False
    )

    party_size: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    status: Mapped[ReservationStatus] = mapped_column(
        SQLAlchemyEnum(ReservationStatus, native_enum=False),
        default=ReservationStatus.PENDING,
        nullable=False
    )

    customer = relationship("User")
    table = relationship("RestaurantTable")