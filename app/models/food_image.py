import uuid

from sqlalchemy import ForeignKey, Uuid, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

class FoodImage(Base):
    __tablename__ = "food_images"

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    food_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("foods.id"),
        nullable=False
    )

    image_url: Mapped[str] = mapped_column(
        String(500),
        nullable=False
    )

    food = relationship("Food")