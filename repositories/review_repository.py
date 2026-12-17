from sqlalchemy import select
from sqlalchemy.orm import Session

from models.review import Review
from repositories.base_repository import BaseRepository


class ReviewRepository(BaseRepository[Review]):

    def __init__(self, db: Session):
        super().__init__(db, Review)

    def find_by_game_id(self, game_id: int) -> list[Review]:
        query = select(Review).where(
            Review.game_id == game_id
        )

        return list(self.db.scalars(query).all())

    def find_by_user_id(self, user_id: int) -> list[Review]:
        query = select(Review).where(
            Review.user_id == user_id
        )

        return list(self.db.scalars(query).all())