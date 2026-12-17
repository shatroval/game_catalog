from sqlalchemy.orm import Session

from models.game import Game
from repositories.game_repository import GameRepository
from services.game_service import GameService
from services.impl.base_service_impl import BaseServiceImpl


class GameServiceImpl(BaseServiceImpl[Game], GameService):

    def __init__(self, db: Session):
        super().__init__(GameRepository(db))

    def find_by_title(self, title: str) -> list[Game]:
        return self.repository.find_by_title(title)

    def find_by_genre_id(self, genre_id: int) -> list[Game]:
        return self.repository.find_by_genre_id(genre_id)

    def find_by_developer_id(
        self, developer_id: int
    ) -> list[Game]:
        return self.repository.find_by_developer_id(
            developer_id
        )