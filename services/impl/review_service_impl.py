from sqlalchemy.orm import Session

from models.review import Review
from repositories.review_repository import ReviewRepository
from services.impl.base_service_impl import BaseServiceImpl


class ReviewServiceImpl(BaseServiceImpl[Review]):

    def __init__(self, db: Session):
        super().__init__(ReviewRepository(db))

    def find_by_game_id(self, game_id: int) -> list[Review]:
        return self.repository.find_by_game_id(game_id)

    def find_by_user_id(self, user_id: int) -> list[Review]:
        return self.repository.find_by_user_id(user_id)