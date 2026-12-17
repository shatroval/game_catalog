from datetime import date
from sqlalchemy import String, ForeignKey, Date
from sqlalchemy.orm import Mapped, mapped_column, relationship

from models.base import Base


class Game(Base):
    __tablename__ = "games"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(150))
    description: Mapped[str] = mapped_column(String(2000))
    release_date: Mapped[date] = mapped_column(Date)

    developer_id: Mapped[int] = mapped_column(
        ForeignKey("developers.id")
    )

    genre_id: Mapped[int] = mapped_column(
        ForeignKey("genres.id")
    )

    developer = relationship("Developer")
    genre = relationship("Genre")