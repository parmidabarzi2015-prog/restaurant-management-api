import uuid
from decimal import Decimal

from sqlalchemy import (
    String,
    ForeignKey,
    Uuid,
    Numeric,
    Integer,
    Boolean,
    CheckConstraint
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class Food(Base):
    __tablename__ = "foods"

    __table_args__ = (
        CheckConstraint(
            "price >= 0",
            name="check_food_price"
        ),
        CheckConstraint(
            "inventory >= 0",
            name="check_food_inventory"
        ),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    description: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True
    )

    price: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),
        nullable=False
    )

    inventory: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False
    )

    is_available: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False
    )

    category_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("categories.id"),
        nullable=False
    )

    category = relationship("Category")