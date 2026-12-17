from fastapi import APIRouter, Depends, Response
from sqlalchemy.orm import Session

from config.database import get_db
from config.security import require_admin
from models.genre import Genre
from schemas.genre import GenreCreate, GenreRead
from services.impl.genre_service_impl import GenreServiceImpl
from controllers.base_controller import BaseController

router = APIRouter(prefix="/api/genres", tags=["Genres"])


def get_controller(db: Session = Depends(get_db)):
    return BaseController(GenreServiceImpl(db), db)


@router.get("", response_model=list[GenreRead])
def get_genres(controller=Depends(get_controller)):
    return controller.find_all()


@router.get("/{genre_id}", response_model=GenreRead)
def get_genre(genre_id: int, controller=Depends(get_controller)):
    return controller.find_by_id(genre_id)


@router.post(
    "", response_model=GenreRead,
    status_code=201,
    dependencies=[Depends(require_admin)]
)
def create_genre(data: GenreCreate, controller=Depends(get_controller)):
    genre = Genre(**data.model_dump())
    return controller.save(genre)


@router.put(
    "/{genre_id}", response_model=GenreRead,
    dependencies=[Depends(require_admin)]
)
def update_genre(
    genre_id: int,
    data: GenreCreate,
    controller=Depends(get_controller)
):
    return controller.update(genre_id, data.model_dump())


@router.delete(
    "/{genre_id}", status_code=204,
    dependencies=[Depends(require_admin)]
)
def delete_genre(genre_id: int, controller=Depends(get_controller)):
    controller.delete_by_id(genre_id)
    return Response(status_code=204)