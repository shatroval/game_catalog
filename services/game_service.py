from abc import abstractmethod

from models.game import Game
from services.base_service import BaseService


class GameService(BaseService[Game]):

    @abstractmethod
    def find_by_title(self, title: str) -> list[Game]:
        pass

    @abstractmethod
    def find_by_genre_id(self, genre_id: int) -> list[Game]:
        pass

    @abstractmethod
    def find_by_developer_id(
        self, developer_id: int
    ) -> list[Game]:
        pass