from abc import abstractmethod

from models.user import User
from services.base_service import BaseService


class UserService(BaseService[User]):

    @abstractmethod
    def find_by_email(self, email: str) -> User | None:
        pass