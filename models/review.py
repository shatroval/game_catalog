from datetime import datetime
from sqlalchemy import String, ForeignKey, DateTime
from sqlalchemy import CheckConstraint, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from models.base import Base


class Review(Base):
    __tablename__ = "reviews"

    __table_args__ = (
        CheckConstraint(
            "rating BETWEEN 1 AND 10",
            name="check_rating"
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    rating: Mapped[int] = mapped_column()
    text: Mapped[str] = mapped_column(String(2000))

    created_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now()
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id")
    )

    game_id: Mapped[int] = mapped_column(
        ForeignKey("games.id")
    )

    user = relationship("User")
    game = relationship("Game")