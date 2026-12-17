from fastapi import FastAPI

from config.settings import APP_NAME

from controllers.genre_controller import router as genre_router
from controllers.developer_controller import router as developer_router
from controllers.game_controller import router as game_router
from controllers.user_controller import router as user_router
from controllers.review_controller import router as review_router

app = FastAPI(title=APP_NAME)

app.include_router(genre_router)
app.include_router(developer_router)
app.include_router(game_router)
app.include_router(user_router)
app.include_router(review_router)


@app.get("/")
def root():
    return {"message": "Game Catalog is running"}