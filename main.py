from fastapi import FastAPI, Depends

from config.settings import APP_NAME
from config.security import require_user, require_admin

from controllers.genre_controller import router as genre_router
from controllers.developer_controller import router as developer_router
from controllers.game_controller import router as game_router
from controllers.user_controller import router as user_router
from controllers.review_controller import router as review_router
from controllers.auth_controller import router as auth_router

app = FastAPI(title=APP_NAME)

app.include_router(auth_router)

app.include_router(
    genre_router, dependencies=[Depends(require_user)]
)

app.include_router(
    developer_router, dependencies=[Depends(require_user)]
)

app.include_router(
    game_router, dependencies=[Depends(require_user)]
)

app.include_router(
    user_router, dependencies=[Depends(require_admin)]
)

app.include_router(
    review_router, dependencies=[Depends(require_user)]
)


@app.get("/", dependencies=[Depends(require_user)])
def root():
    return {"message": "Game Catalog is running"}