from datetime import date

import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from pwdlib import PasswordHash

from main import app
from config.settings import DATABASE_URL
from config.database import get_db
from models import Base, Game, Genre, Developer, User


@pytest.fixture(scope="module")
def test_engine():
    engine = create_engine(
        DATABASE_URL.set(database="game_catalog_test")
    )

    Base.metadata.create_all(bind=engine)

    yield engine

    engine.dispose()


@pytest.fixture
def setup(test_engine):
    connection = test_engine.connect()
    transaction = connection.begin()

    db = Session(
        bind=connection,
        join_transaction_mode="create_savepoint"
    )

    def override_get_db():
        yield db

    app.dependency_overrides[get_db] = override_get_db

    try:
        genre = Genre(
            name="RPG",
            description="Ролевые игры"
        )

        developer = Developer(
            name="CD Projekt Red",
            country="Польша"
        )

        admin = User(
            username="TestAdmin",
            email="testadmin@example.com",
            password_hash=PasswordHash.recommended().hash(
                "TestPassword-123!"
            ),
            role="admin"
        )

        db.add_all([genre, developer, admin])
        db.commit()

        genre_id = genre.id
        developer_id = developer.id

        with TestClient(app) as client:
            response = client.post(
                "/api/auth/login",
                json={
                    "email": "testadmin@example.com",
                    "password": "TestPassword-123!"
                }
            )

            assert response.status_code == 200

            token = response.json()["access_token"]

            client.headers.update({
                "Authorization": f"Bearer {token}"
            })

            try:
                yield client, db, genre_id, developer_id
            finally:
                client.post("/api/auth/logout")

    finally:
        app.dependency_overrides.pop(get_db, None)

        db.close()
        transaction.rollback()
        connection.close()


def create_test_game(db, genre_id, developer_id):
    game = Game(
        title="The Witcher 3: Wild Hunt",
        description="Ролевая игра с открытым миром",
        release_date=date(2015, 5, 19),
        genre_id=genre_id,
        developer_id=developer_id
    )

    db.add(game)
    db.commit()
    db.refresh(game)

    return game


def test_get_all_games_empty(setup):
    client, db, genre_id, developer_id = setup

    response = client.get("/api/games")

    assert response.status_code == 200
    assert response.headers["content-type"] == "application/json"
    assert response.json() == []


def test_create_game(setup):
    client, db, genre_id, developer_id = setup

    data = {
        "title": "The Witcher 3: Wild Hunt",
        "description": "Ролевая игра с открытым миром",
        "release_date": "2015-05-19",
        "genre_id": genre_id,
        "developer_id": developer_id
    }

    response = client.post("/api/games", json=data)

    assert response.status_code == 201
    assert response.headers["content-type"] == "application/json"
    assert response.json()["title"] == "The Witcher 3: Wild Hunt"
    assert response.json()["genre_id"] == genre_id
    assert response.json()["developer_id"] == developer_id


def test_get_game_by_id_exists(setup):
    client, db, genre_id, developer_id = setup

    game = create_test_game(db, genre_id, developer_id)

    response = client.get(f"/api/games/{game.id}")

    assert response.status_code == 200
    assert response.json()["id"] == game.id
    assert response.json()["title"] == "The Witcher 3: Wild Hunt"


def test_get_game_by_id_not_exists(setup):
    client, db, genre_id, developer_id = setup

    response = client.get("/api/games/999")

    assert response.status_code == 404


def test_search_games(setup):
    client, db, genre_id, developer_id = setup

    create_test_game(db, genre_id, developer_id)

    response = client.get(
        "/api/games/search",
        params={"title": "witcher"}
    )

    assert response.status_code == 200
    assert response.headers["content-type"] == "application/json"

    result = response.json()

    assert len(result) == 1
    assert result[0]["title"] == "The Witcher 3: Wild Hunt"