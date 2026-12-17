from sqlalchemy.orm import Session

from models.user import User
from repositories.user_repository import UserRepository
from services.user_service import UserService
from services.impl.base_service_impl import BaseServiceImpl


class UserServiceImpl(BaseServiceImpl[User], UserService):

    def __init__(self, db: Session):
        super().__init__(UserRepository(db))

    def find_by_email(self, email: str) -> User | None:
        return self.repository.find_by_email(email)