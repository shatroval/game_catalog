from fastapi import APIRouter, Depends, Response
from sqlalchemy.orm import Session

from config.database import get_db
from config.security import require_admin
from models.game import Game
from schemas.game import GameCreate, GameRead
from services.impl.game_service_impl import GameServiceImpl
from controllers.base_controller import BaseController

router = APIRouter(prefix="/api/games", tags=["Games"])


def get_controller(db: Session = Depends(get_db)):
    return BaseController(GameServiceImpl(db), db)


def to_dto(game: Game) -> GameRead:
    return GameRead(
        id=game.id,
        title=game.title,
        description=game.description,
        release_date=game.release_date,
        genre_id=game.genre_id,
        developer_id=game.developer_id,
        genre_name=game.genre.name,
        developer_name=game.developer.name
    )


@router.get("", response_model=list[GameRead])
def get_games(controller=Depends(get_controller)):
    return [to_dto(game) for game in controller.find_all()]


@router.get("/search", response_model=list[GameRead])
def search_games(title: str, controller=Depends(get_controller)):
    games = controller.service.find_by_title(title)
    return [to_dto(game) for game in games]


@router.get("/genre/{genre_id}", response_model=list[GameRead])
def get_games_by_genre(
    genre_id: int,
    controller=Depends(get_controller)
):
    games = controller.service.find_by_genre_id(genre_id)
    return [to_dto(game) for game in games]


@router.get("/developer/{developer_id}", response_model=list[GameRead])
def get_games_by_developer(
    developer_id: int,
    controller=Depends(get_controller)
):
    games = controller.service.find_by_developer_id(developer_id)
    return [to_dto(game) for game in games]


@router.get("/{game_id}", response_model=GameRead)
def get_game(game_id: int, controller=Depends(get_controller)):
    return to_dto(controller.find_by_id(game_id))


@router.post(
    "", response_model=GameRead,
    status_code=201,
    dependencies=[Depends(require_admin)]
)
def create_game(
    data: GameCreate,
    controller=Depends(get_controller)
):
    game = Game(**data.model_dump())
    return to_dto(controller.save(game))


@router.put(
    "/{game_id}", response_model=GameRead,
    dependencies=[Depends(require_admin)]
)
def update_game(
    game_id: int,
    data: GameCreate,
    controller=Depends(get_controller)
):
    game = controller.update(game_id, data.model_dump())
    return to_dto(game)


@router.delete(
    "/{game_id}", status_code=204,
    dependencies=[Depends(require_admin)]
)
def delete_game(game_id: int, controller=Depends(get_controller)):
    controller.delete_by_id(game_id)
    return Response(status_code=204)