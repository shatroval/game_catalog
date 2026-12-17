from typing import TypeVar

from models.base import Base
from services.base_service import BaseService
from repositories.base_repository import BaseRepository

T = TypeVar("T", bound=Base)


class BaseServiceImpl(BaseService[T]):

    def __init__(self, repository: BaseRepository[T]):
        self.repository = repository

    def find_all(self) -> list[T]:
        return self.repository.find_all()

    def find_by_id(self, entity_id: int) -> T | None:
        return self.repository.find_by_id(entity_id)

    def save(self, entity: T) -> T:
        return self.repository.save(entity)

    def delete_by_id(self, entity_id: int) -> None:
        self.repository.delete_by_id(entity_id)