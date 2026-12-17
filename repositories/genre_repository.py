from sqlalchemy import select
from sqlalchemy.orm import Session

from models.genre import Genre
from repositories.base_repository import BaseRepository


class GenreRepository(BaseRepository[Genre]):

    def __init__(self, db: Session):
        super().__init__(db, Genre)

    def find_by_name(self, name: str) -> Genre | None:
        query = select(Genre).where(
            Genre.name == name
        )

        return self.db.scalars(query).first()