from typing import Generic, TypeVar

from sqlalchemy import select
from sqlalchemy.orm import Session

from models.base import Base

T = TypeVar("T", bound=Base)


class BaseRepository(Generic[T]):

    def __init__(self, db: Session, model: type[T]):
        self.db = db
        self.model = model

    def find_all(self) -> list[T]:
        return list(
            self.db.scalars(select(self.model)).all()
        )

    def find_by_id(self, entity_id: int) -> T | None:
        return self.db.get(self.model, entity_id)

    def save(self, entity: T) -> T:
        self.db.add(entity)
        self.db.commit()
        self.db.refresh(entity)
        return entity

    def delete_by_id(self, entity_id: int) -> None:
        entity = self.find_by_id(entity_id)

        if entity is not None:
            self.db.delete(entity)
            self.db.commit()