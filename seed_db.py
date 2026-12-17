from datetime import date

from pwdlib import PasswordHash
from sqlalchemy import select

from config.database import SessionLocal
from models import Genre, Developer, Game, User, Review


password_hash = PasswordHash.recommended()


def seed_db():
    with SessionLocal.begin() as db:

        if db.scalars(select(Game)).first() is not None:
            print("Тестовые данные уже существуют.")
            return

        # Жанры
        rpg = Genre(
            name="RPG",
            description="Ролевые игры"
        )

        puzzle = Genre(
            name="Puzzle",
            description="Головоломки"
        )

        action = Genre(
            name="Action",
            description="Экшен-игры"
        )

        # Разработчики
        cdpr = Developer(
            name="CD Projekt Red",
            country="Польша"
        )

        fromsoftware = Developer(
            name="FromSoftware",
            country="Япония"
        )

        valve = Developer(
            name="Valve",
            country="США"
        )

        # Видеоигры
        witcher = Game(
            title="The Witcher 3: Wild Hunt",
            description="Ролевая игра с открытым миром",
            release_date=date(2015, 5, 19),
            genre=rpg,
            developer=cdpr
        )

        cyberpunk = Game(
            title="Cyberpunk 2077",
            description="Ролевая игра в мире киберпанка",
            release_date=date(2020, 12, 10),
            genre=rpg,
            developer=cdpr
        )

        elden_ring = Game(
            title="Elden Ring",
            description="Ролевая игра в жанре тёмного фэнтези",
            release_date=date(2022, 2, 25),
            genre=rpg,
            developer=fromsoftware
        )

        portal = Game(
            title="Portal 2",
            description="Головоломка от первого лица",
            release_date=date(2011, 4, 19),
            genre=puzzle,
            developer=valve
        )

        half_life = Game(
            title="Half-Life 2",
            description="Шутер от первого лица",
            release_date=date(2004, 11, 16),
            genre=action,
            developer=valve
        )

        # Пользователи
        admin = User(
            username="Admin",
            email="admin@example.com",
            password_hash=password_hash.hash(
                "DemoAdmin-2026!"
            ),
            role="admin"
        )

        player = User(
            username="Player1",
            email="player@example.com",
            password_hash=password_hash.hash(
                "DemoPlayer-2026!"
            ),
            role="user"
        )

        # Отзывы
        review1 = Review(
            rating=10,
            text="Отличная игра!",
            user=player,
            game=witcher
        )

        review2 = Review(
            rating=9,
            text="Интересный игровой мир.",
            user=player,
            game=cyberpunk
        )

        review3 = Review(
            rating=10,
            text="Отличные головоломки.",
            user=player,
            game=portal
        )

        db.add_all([
            rpg, puzzle, action,
            cdpr, fromsoftware, valve,
            witcher, cyberpunk, elden_ring,
            portal, half_life,
            admin, player,
            review1, review2, review3
        ])

    print("Тестовые данные успешно добавлены!")


if __name__ == "__main__":
    seed_db()