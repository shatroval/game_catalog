from sqlalchemy import select
from sqlalchemy.orm import Session

from models.developer import Developer
from repositories.base_repository import BaseRepository


class DeveloperRepository(BaseRepository[Developer]):

    def __init__(self, db: Session):
        super().__init__(db, Developer)

    def find_by_country(self, country: str) -> list[Developer]:
        query = select(Developer).where(
            Developer.country == country
        )

        return list(self.db.scalars(query).all())