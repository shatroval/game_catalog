from secrets import token_urlsafe

from sqlalchemy.orm import Session
from pwdlib import PasswordHash

from models.user import User
from services.impl.user_service_impl import UserServiceImpl

password_hash = PasswordHash.recommended()
dummy_hash = password_hash.hash(token_urlsafe(32))


class AuthService:

    def __init__(self, db: Session):
        self.user_service = UserServiceImpl(db)

    def authenticate(self, email: str, password: str) -> User | None:
        user = self.user_service.find_by_email(email)

        stored_hash = user.password_hash if user else dummy_hash
        valid = password_hash.verify(password, stored_hash)

        if user is None or not valid:
            return None

        return user