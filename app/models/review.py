import uuid

from sqlalchemy import ForeignKey, Uuid, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, Uuid, Integer, String, CheckConstraint

from app.models.base import Base

class Review(Base):
    __tablename__ = "reviews"

    __table_args__ = (
    CheckConstraint("rating >= 1 AND rating <= 5", name="check_rating_range"),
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

    restaurant_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("restaurants.id"),
        nullable=False
    )

    rating: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    content: Mapped[str | None] = mapped_column(
        String(1000),
        nullable=True
    )

    customer = relationship("User")
    restaurant = relationship("Restaurant")