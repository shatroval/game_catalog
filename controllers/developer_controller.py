from fastapi import APIRouter, Depends, Response
from sqlalchemy.orm import Session

from config.database import get_db
from config.security import require_admin
from models.developer import Developer
from schemas.developer import DeveloperCreate, DeveloperRead
from services.impl.developer_service_impl import DeveloperServiceImpl
from controllers.base_controller import BaseController

router = APIRouter(
    prefix="/api/developers",
    tags=["Developers"]
)


def get_controller(db: Session = Depends(get_db)):
    return BaseController(DeveloperServiceImpl(db), db)


@router.get("", response_model=list[DeveloperRead])
def get_developers(controller=Depends(get_controller)):
    return controller.find_all()


@router.get("/{developer_id}", response_model=DeveloperRead)
def get_developer(
    developer_id: int,
    controller=Depends(get_controller)
):
    return controller.find_by_id(developer_id)


@router.post(
    "", response_model=DeveloperRead,
    status_code=201,
    dependencies=[Depends(require_admin)]
)
def create_developer(
    data: DeveloperCreate,
    controller=Depends(get_controller)
):
    developer = Developer(**data.model_dump())
    return controller.save(developer)


@router.put(
    "/{developer_id}", response_model=DeveloperRead,
    dependencies=[Depends(require_admin)]
)
def update_developer(
    developer_id: int,
    data: DeveloperCreate,
    controller=Depends(get_controller)
):
    return controller.update(developer_id, data.model_dump())


@router.delete(
    "/{developer_id}", status_code=204,
    dependencies=[Depends(require_admin)]
)
def delete_developer(
    developer_id: int,
    controller=Depends(get_controller)
):
    controller.delete_by_id(developer_id)
    return Response(status_code=204)