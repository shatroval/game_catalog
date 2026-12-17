from typing import Generic, TypeVar

from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from models.base import Base
from services.base_service import BaseService

T = TypeVar("T", bound=Base)


class BaseController(Generic[T]):

    def __init__(self, service: BaseService[T], db: Session):
        self.service = service
        self.db = db

    def find_all(self) -> list[T]:
        return self.service.find_all()

    def find_by_id(self, entity_id: int) -> T:
        entity = self.service.find_by_id(entity_id)

        if entity is None:
            raise HTTPException(
                status_code=404,
                detail="Запись не найдена"
            )

        return entity

    def save(self, entity: T) -> T:
        try:
            return self.service.save(entity)
        except IntegrityError:
            self.db.rollback()
            raise HTTPException(
                status_code=409,
                detail="Нарушение ограничений базы данных"
            )

    def update(self, entity_id: int, values: dict) -> T:
        entity = self.find_by_id(entity_id)

        for key, value in values.items():
            setattr(entity, key, value)

        return self.save(entity)

    def delete_by_id(self, entity_id: int):
        self.find_by_id(entity_id)

        try:
            self.service.delete_by_id(entity_id)
        except IntegrityError:
            self.db.rollback()
            raise HTTPException(
                status_code=409,
                detail="Невозможно удалить связанную запись"
            )