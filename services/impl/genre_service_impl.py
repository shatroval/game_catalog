from sqlalchemy.orm import Session

from models.genre import Genre
from repositories.genre_repository import GenreRepository
from services.impl.base_service_impl import BaseServiceImpl


class GenreServiceImpl(BaseServiceImpl[Genre]):

    def __init__(self, db: Session):
        super().__init__(GenreRepository(db))

    def find_by_name(self, name: str) -> Genre | None:
        return self.repository.find_by_name(name)