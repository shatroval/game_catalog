from fastapi import APIRouter, Depends, Response
from sqlalchemy.orm import Session

from config.database import get_db
from config.sessions import session_store, SESSION_TIMEOUT
from config.security import (
    get_current_user,
    get_session_token,
    unauthorized
)
from models.user import User
from schemas.auth import LoginRequest, LoginResponse
from schemas.user import UserRead
from services.auth_service import AuthService

router = APIRouter(prefix="/api/auth", tags=["Auth"])


@router.post("/login", response_model=LoginResponse)
def login(
    data: LoginRequest,
    response: Response,
    db: Session = Depends(get_db)
):
    user = AuthService(db).authenticate(
        str(data.email),
        data.password.get_secret_value()
    )

    if user is None:
        raise unauthorized("Неверный email или пароль")

    token = session_store.create(user.id)

    response.headers["Cache-Control"] = "no-store"

    return LoginResponse(
        access_token=token,
        expires_in=SESSION_TIMEOUT,
        user=UserRead.model_validate(user)
    )


@router.post("/logout", status_code=204)
def logout(
    token: str = Depends(get_session_token),
    user: User = Depends(get_current_user)
):
    session_store.delete(token)
    return Response(status_code=204)