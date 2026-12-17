from sqlalchemy import select
from sqlalchemy.orm import Session

from models.game import Game
from repositories.base_repository import BaseRepository


class GameRepository(BaseRepository[Game]):

    def __init__(self, db: Session):
        super().__init__(db, Game)

    def find_by_title(self, title: str) -> list[Game]:
        query = select(Game).where(
            Game.title.ilike(f"%{title}%")
        )

        return list(self.db.scalars(query).all())

    def find_by_genre_id(self, genre_id: int) -> list[Game]:
        query = select(Game).where(
            Game.genre_id == genre_id
        )

        return list(self.db.scalars(query).all())

    def find_by_developer_id(
        self, developer_id: int
    ) -> list[Game]:
        query = select(Game).where(
            Game.developer_id == developer_id
        )

        return list(self.db.scalars(query).all())