from sqlalchemy import inspect

from config.database import engine
from models import Base


def init_db():
    Base.metadata.create_all(bind=engine)

    print("Таблицы успешно созданы:")

    for table in inspect(engine).get_table_names():
        print(table)


if __name__ == "__main__":
    init_db()