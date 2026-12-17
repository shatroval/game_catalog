from fastapi import APIRouter, Depends, Response, HTTPException
from sqlalchemy.orm import Session
from pwdlib import PasswordHash

from config.database import get_db
from models.user import User
from schemas.user import UserCreate, UserUpdate, UserRead
from services.impl.user_service_impl import UserServiceImpl
from controllers.base_controller import BaseController

router = APIRouter(prefix="/api/users", tags=["Users"])

password_hash = PasswordHash.recommended()


def get_controller(db: Session = Depends(get_db)):
    return BaseController(UserServiceImpl(db), db)


@router.get("", response_model=list[UserRead])
def get_users(controller=Depends(get_controller)):
    return controller.find_all()


@router.get("/email/{email}", response_model=UserRead)
def get_user_by_email(email: str, controller=Depends(get_controller)):
    user = controller.service.find_by_email(email)

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="Пользователь не найден"
        )

    return user


@router.get("/{user_id}", response_model=UserRead)
def get_user(user_id: int, controller=Depends(get_controller)):
    return controller.find_by_id(user_id)


@router.post("", response_model=UserRead, status_code=201)
def create_user(
    data: UserCreate,
    controller=Depends(get_controller)
):
    user = User(
        username=data.username,
        email=str(data.email),
        password_hash=password_hash.hash(data.password),
        role="user"
    )

    return controller.save(user)


@router.put("/{user_id}", response_model=UserRead)
def update_user(
    user_id: int,
    data: UserUpdate,
    controller=Depends(get_controller)
):
    values = data.model_dump(exclude={"password"})

    if data.password is not None:
        values["password_hash"] = password_hash.hash(data.password)

    return controller.update(user_id, values)


@router.delete("/{user_id}", status_code=204)
def delete_user(user_id: int, controller=Depends(get_controller)):
    controller.delete_by_id(user_id)
    return Response(status_code=204)