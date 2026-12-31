import uuid
from datetime import datetime
from decimal import Decimal
from enum import Enum

from sqlalchemy import (
    String,
    Uuid,
    Numeric,
    DateTime,
    Integer,
    Boolean,
    ForeignKey,
    Enum as SQLAlchemyEnum,
    CheckConstraint
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class DiscountType(str, Enum):
    PERCENTAGE = "percentage"
    FIXED_AMOUNT = "fixed_amount"


class Coupon(Base):
    __tablename__ = "coupons"

    __table_args__ = (
        CheckConstraint(
            "discount > 0",
            name="check_discount_positive"
        ),
        CheckConstraint(
            "discount_type != 'PERCENTAGE' OR discount <= 100",
            name="check_percentage_limit"
        ),
        CheckConstraint(
            "usage_limit > 0",
            name="check_usage_limit_positive"
        ),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    code: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False
    )

    discount: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),
        nullable=False
    )

    discount_type: Mapped[DiscountType] = mapped_column(
        SQLAlchemyEnum(DiscountType, native_enum=False),
        nullable=False
    )

    expiration_date: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False
    )

    usage_limit: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False
    )

    restaurant_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("restaurants.id"),
        nullable=False
    )

    restaurant = relationship("Restaurant")