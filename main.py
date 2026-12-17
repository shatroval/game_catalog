from fastapi import FastAPI
from config.settings import APP_NAME

app = FastAPI(title=APP_NAME)


@app.get("/")
def root():
    return {"message": "Game Catalog is running"}