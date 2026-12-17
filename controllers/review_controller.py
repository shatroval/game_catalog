from fastapi import APIRouter, Depends, Response
from sqlalchemy.orm import Session

from config.database import get_db
from models.review import Review
from schemas.review import ReviewCreate, ReviewRead
from services.impl.review_service_impl import ReviewServiceImpl
from controllers.base_controller import BaseController

router = APIRouter(prefix="/api/reviews", tags=["Reviews"])


def get_controller(db: Session = Depends(get_db)):
    return BaseController(ReviewServiceImpl(db), db)


@router.get("", response_model=list[ReviewRead])
def get_reviews(controller=Depends(get_controller)):
    return controller.find_all()


@router.get("/game/{game_id}", response_model=list[ReviewRead])
def get_reviews_by_game(
    game_id: int,
    controller=Depends(get_controller)
):
    return controller.service.find_by_game_id(game_id)


@router.get("/user/{user_id}", response_model=list[ReviewRead])
def get_reviews_by_user(
    user_id: int,
    controller=Depends(get_controller)
):
    return controller.service.find_by_user_id(user_id)


@router.get("/{review_id}", response_model=ReviewRead)
def get_review(review_id: int, controller=Depends(get_controller)):
    return controller.find_by_id(review_id)


@router.post("", response_model=ReviewRead, status_code=201)
def create_review(
    data: ReviewCreate,
    controller=Depends(get_controller)
):
    review = Review(**data.model_dump())
    return controller.save(review)


@router.put("/{review_id}", response_model=ReviewRead)
def update_review(
    review_id: int,
    data: ReviewCreate,
    controller=Depends(get_controller)
):
    return controller.update(review_id, data.model_dump())


@router.delete("/{review_id}", status_code=204)
def delete_review(review_id: int, controller=Depends(get_controller)):
    controller.delete_by_id(review_id)
    return Response(status_code=204)