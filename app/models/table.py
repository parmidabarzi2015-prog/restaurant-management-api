import uuid
from enum import Enum

from sqlalchemy import (
    Uuid,
    ForeignKey,
    Integer,
    Enum as SQLAlchemyEnum,
    CheckConstraint
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class TableStatus(str, Enum):
    AVAILABLE = "available"
    UNAVAILABLE = "unavailable"


class RestaurantTable(Base):
    __tablename__ = "tables"

    __table_args__ = (
        CheckConstraint(
            "table_number > 0",
            name="check_table_number_positive"
        ),
        CheckConstraint(
            "capacity > 0",
            name="check_table_capacity_positive"
        ),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    table_number: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    capacity: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    status: Mapped[TableStatus] = mapped_column(
        SQLAlchemyEnum(TableStatus, native_enum=False),
        default=TableStatus.AVAILABLE,
        nullable=False
    )

    restaurant_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("restaurants.id"),
        nullable=False
    )

    restaurant = relationship("Restaurant")