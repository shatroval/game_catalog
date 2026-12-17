from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from config.database import get_db
from config.sessions import session_store
from models.user import User
from services.impl.user_service_impl import UserServiceImpl

bearer_scheme = HTTPBearer(auto_error=False)


def unauthorized(message="Требуется аутентификация"):
    return HTTPException(
        status_code=401,
        detail=message,
        headers={"WWW-Authenticate": "Bearer"}
    )


def get_session_token(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme)
) -> str:
    if credentials is None:
        raise unauthorized()

    return credentials.credentials


def get_current_user(
    token: str = Depends(get_session_token),
    db: Session = Depends(get_db)
) -> User:
    user_id = session_store.get_user_id(token)

    if user_id is None:
        raise unauthorized("Недействительная или истекшая сессия")

    user = UserServiceImpl(db).find_by_id(user_id)

    if user is None:
        session_store.delete(token)
        raise unauthorized()

    return user


def require_user(
    user: User = Depends(get_current_user)
) -> User:
    if user.role not in ("user", "admin"):
        raise HTTPException(
            status_code=403,
            detail="Недостаточно прав доступа"
        )

    return user


def require_admin(
    user: User = Depends(require_user)
) -> User:
    if user.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Требуются права администратора"
        )

    return user