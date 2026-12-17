from sqlalchemy.orm import Session

from models.developer import Developer
from repositories.developer_repository import DeveloperRepository
from services.impl.base_service_impl import BaseServiceImpl


class DeveloperServiceImpl(BaseServiceImpl[Developer]):

    def __init__(self, db: Session):
        super().__init__(DeveloperRepository(db))

    def find_by_country(self, country: str) -> list[Developer]:
        return self.repository.find_by_country(country)