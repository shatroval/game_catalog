from datetime import date

from models import Genre, Developer, Game, User, Review


genre = Genre(
    name="RPG",
    description="Ролевые игры"
)

developer = Developer(
    name="CD Projekt Red",
    country="Польша"
)

game = Game(
    title="The Witcher 3: Wild Hunt",
    description="Ролевая игра с открытым миром",
    release_date=date(2015, 5, 19),
    genre=genre,
    developer=developer
)

user = User(
    username="Player1",
    email="player@example.com",
    password_hash="demo-placeholder",
    role="user"
)

review = Review(
    rating=10,
    text="Отличная игра!",
    user=user,
    game=game
)

print("Каталог видеоигр")
print("----------------------------")
print(f"Игра: {game.title}")
print(f"Жанр: {game.genre.name}")
print(f"Разработчик: {game.developer.name}")
print(f"Дата выхода: {game.release_date}")
print("----------------------------")
print(f"Пользователь: {review.user.username}")
print(f"Оценка: {review.rating}/10")
print(f"Отзыв: {review.text}")