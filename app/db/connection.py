from sqlmodel import create_engine, SQLModel, Session
import os
from typing import Generator

DATABASE_URL = f"postgresql://{os.getenv('DB_USER', 'postgres')}:{os.getenv('DB_PASSWORD', 'root')}@{os.getenv('DB_HOST', 'localhost')}:{os.getenv('DB_PORT', 5432)}/{os.getenv('DB_NAME', 'car_rental')}"

engine = create_engine(DATABASE_URL, echo=True)

def create_db_and_tables():
    """
    Создает все таблицы, определенные в моделях SQLModel.
    """
    SQLModel.metadata.create_all(engine)

def get_session() -> Generator[Session, None, None]:
    """
    Генератор сессий для работы с базой данных.
    Используется в контроллерах для выполнения операций.
    """
    with Session(engine) as session:
        yield session