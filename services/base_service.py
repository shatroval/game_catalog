from abc import ABC, abstractmethod
from typing import TypeVar, Generic

T = TypeVar("T")


class BaseService(ABC, Generic[T]):

    @abstractmethod
    def find_all(self) -> list[T]:
        pass

    @abstractmethod
    def find_by_id(self, entity_id: int) -> T | None:
        pass

    @abstractmethod
    def save(self, entity: T) -> T:
        pass

    @abstractmethod
    def delete_by_id(self, entity_id: int) -> None:
        pass