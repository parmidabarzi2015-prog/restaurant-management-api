import uuid

from sqlalchemy import ForeignKey, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, Uuid, UniqueConstraint

from app.models.base import Base

class Favorite(Base):
    __tablename__ = "favorites"

    __table_args__ = (
    UniqueConstraint(
        "user_id",
        "restaurant_id",
        name="unique_user_restaurant_favorite"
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

    restaurant_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("restaurants.id"),
        nullable=False
    )

    user = relationship("User")
    restaurant = relationship("Restaurant")