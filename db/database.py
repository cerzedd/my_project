import psycopg2
import os
conn = None
cursor = None

def init_db():
    """
    Инициализирует подключение к базе данных PostgreSQL.
    Создает подключение и курсор.
    Возвращает кортеж (conn, cursor).
    """
    global conn, cursor

    try:
        conn = psycopg2.connect(
            host=os.getenv('DB_HOST', 'localhost'),
            port=int(os.getenv('DB_PORT', 5432)),
            database=os.getenv('DB_NAME', 'car_rental'),
            user=os.getenv('DB_USER', 'postgres'),
            password=os.getenv('DB_PASSWORD', 'password')
        )

        cursor = conn.cursor()
        cursor.execute("SELECT 1")
        print("Подключение к базе данных PostgreSQL установлено успешно!")

        return conn, cursor

    except Exception as e:
        print(f"Ошибка при инициализации базы данных: {e}")
        return None, None