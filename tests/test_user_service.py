from unittest.mock import Mock, patch

import pytest

from models import User
from repositories.user_repository import UserRepository
from services.impl.user_service_impl import UserServiceImpl


@pytest.fixture
def setup():
    repository = Mock(spec=UserRepository)

    with patch(
        "services.impl.user_service_impl.UserRepository",
        return_value=repository
    ):
        service = UserServiceImpl(Mock())

    user = User(
        id=1,
        username="TestUser",
        email="test@example.com",
        password_hash="test_password_hash",
        role="user"
    )

    return repository, service, user


def test_save_user(setup):
    repository, service, user = setup

    repository.save.return_value = user

    result = service.save(user)

    assert result.email == "test@example.com"
    assert result.password_hash == "test_password_hash"
    repository.save.assert_called_once_with(user)


def test_find_by_email_exists(setup):
    repository, service, user = setup

    repository.find_by_email.return_value = user

    result = service.find_by_email("test@example.com")

    assert result is not None
    assert result.email == "test@example.com"
    repository.find_by_email.assert_called_once_with(
        "test@example.com"
    )


def test_find_by_email_not_exists(setup):
    repository, service, user = setup

    repository.find_by_email.return_value = None

    result = service.find_by_email("nonexistent@example.com")

    assert result is None
    repository.find_by_email.assert_called_once_with(
        "nonexistent@example.com"
    )