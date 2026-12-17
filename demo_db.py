from datetime import date

from config.database import SessionLocal
from models import Game
from services.impl import (
    GameServiceImpl,
    GenreServiceImpl,
    DeveloperServiceImpl,
    UserServiceImpl,
    ReviewServiceImpl
)


def demo():
    with SessionLocal() as db:

        games = GameServiceImpl(db)
        genres = GenreServiceImpl(db)
        developers = DeveloperServiceImpl(db)
        users = UserServiceImpl(db)
        reviews = ReviewServiceImpl(db)

        # Получение всех игр
        print("Все игры:")

        for game in games.find_all():
            print(f"{game.id}. {game.title}")

        # Поиск игр
        print("\nПоиск по названию 'witcher':")

        for game in games.find_by_title("witcher"):
            print(game.title)

        # Поиск по жанру
        rpg = genres.find_by_name("RPG")

        print("\nИгры жанра RPG:")

        for game in games.find_by_genre_id(rpg.id):
            print(game.title)

        # Поиск разработчиков
        cdpr = developers.find_by_country("Польша")[0]

        print("\nИгры разработчика CD Projekt Red:")

        for game in games.find_by_developer_id(cdpr.id):
            print(game.title)

        # Создание новой игры
        new_game = Game(
            title="Test Game",
            description="Тестовая игра",
            release_date=date(2026, 1, 1),
            genre_id=rpg.id,
            developer_id=cdpr.id
        )

        created = games.save(new_game)
        game_id = created.id

        print("\nCREATE:", created.title)

        # Чтение по ID
        found = games.find_by_id(game_id)

        print("READ:", found.title)

        # Обновление
        found.title = "Updated Test Game"
        games.save(found)

        print("UPDATE:", found.title)

        # Удаление
        games.delete_by_id(game_id)

        print("DELETE: игра удалена")
        print("Поиск после удаления:", games.find_by_id(game_id))

        # Поиск пользователя
        user = users.find_by_email("player@example.com")

        print("\nПользователь:", user.username)

        # Получение отзывов
        print("Отзывы пользователя:")

        for review in reviews.find_by_user_id(user.id):
            print(
                f"{review.game.title}: "
                f"{review.rating}/10"
            )


if __name__ == "__main__":
    demo()