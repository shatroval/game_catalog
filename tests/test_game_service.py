from datetime import date
from unittest.mock import Mock, patch

import pytest

from models import Game, Genre, Developer
from repositories.game_repository import GameRepository
from services.impl.game_service_impl import GameServiceImpl


@pytest.fixture
def setup():
    repository = Mock(spec=GameRepository)

    with patch(
        "services.impl.game_service_impl.GameRepository",
        return_value=repository
    ):
        service = GameServiceImpl(Mock())

    genre = Genre(
        id=1,
        name="RPG",
        description="Ролевые игры"
    )

    developer = Developer(
        id=1,
        name="CD Projekt Red",
        country="Польша"
    )

    game = Game(
        id=1,
        title="The Witcher 3: Wild Hunt",
        description="Ролевая игра с открытым миром",
        release_date=date(2015, 5, 19),
        genre_id=1,
        developer_id=1,
        genre=genre,
        developer=developer
    )

    return repository, service, game


def test_find_all(setup):
    repository, service, game = setup

    repository.find_all.return_value = [game]

    result = service.find_all()

    assert len(result) == 1
    assert result[0].title == "The Witcher 3: Wild Hunt"
    repository.find_all.assert_called_once_with()


def test_find_by_id_exists(setup):
    repository, service, game = setup

    repository.find_by_id.return_value = game

    result = service.find_by_id(1)

    assert result is not None
    assert result.title == "The Witcher 3: Wild Hunt"
    repository.find_by_id.assert_called_once_with(1)


def test_find_by_id_not_exists(setup):
    repository, service, game = setup

    repository.find_by_id.return_value = None

    result = service.find_by_id(999)

    assert result is None
    repository.find_by_id.assert_called_once_with(999)


def test_save(setup):
    repository, service, game = setup

    repository.save.return_value = game

    result = service.save(game)

    assert result.title == "The Witcher 3: Wild Hunt"
    repository.save.assert_called_once_with(game)


def test_delete_by_id(setup):
    repository, service, game = setup

    service.delete_by_id(1)

    repository.delete_by_id.assert_called_once_with(1)


def test_find_by_title(setup):
    repository, service, game = setup

    repository.find_by_title.return_value = [game]

    result = service.find_by_title("witcher")

    assert len(result) == 1
    assert result[0].title == "The Witcher 3: Wild Hunt"
    repository.find_by_title.assert_called_once_with("witcher")


def test_find_by_developer_id(setup):
    repository, service, game = setup

    repository.find_by_developer_id.return_value = [game]

    result = service.find_by_developer_id(1)

    assert len(result) == 1
    assert result[0].title == "The Witcher 3: Wild Hunt"
    repository.find_by_developer_id.assert_called_once_with(1)