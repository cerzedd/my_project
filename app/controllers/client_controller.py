from db.database import conn, cursor

# controllers/client_controller.py
from db.database import cursor, conn

def get_list_clients():
    """Получает список всех клиентов."""
    if cursor is None:
        raise Exception("Cursor is None! Check database connection.")
    try:
        cursor.execute("SELECT * FROM clients")
        return cursor.fetchall()
    except Exception as e:
        print(f"Ошибка при получении списка клиентов: {e}")
        return []
def add_client(driver_license, full_name, passport_data, address) -> bool:
    """
    Добавляет нового клиента в базу данных (Create).
    :param driver_license: Номер вод. удостоверения
    :param full_name: ФИО клиента
    :param passport_ Паспортные данные
    :param address: Адрес
    :return: True, если добавление успешно, иначе False
    """
    try:
        cursor.execute(
            "INSERT INTO clients (driver_license, full_name, passport_data, address, is_active) VALUES (%s, %s, %s, %s, %s)",
            (driver_license, full_name, passport_data, address, True)
        )
        conn.commit()
        return True
    except Exception as e:
        print(f"Ошибка при добавлении клиента: {e}")
        return False

def get_client_by_license(license_number):
    """
    Находит клиента по номеру водительского удостоверения (Read).
    :param license_number: Номер вод. удостоверения
    :return: Кортеж с данными клиента или None
    """
    try:
        cursor.execute(
            "SELECT client_id, driver_license, full_name, passport_data, address, is_active FROM clients WHERE driver_license = %s",
            (license_number,)
        )
        return cursor.fetchone()
    except Exception as e:
        print(f"Ошибка при поиске клиента: {e}")
        return None

def search_clients_by_name_or_address(search_term):
    """
    Ищет клиентов по фрагментам ФИО или адреса (Read).
    :param search_term: Строка для поиска
    :return: Список кортежей с данными клиентов
    """
    try:
        cursor.execute(
            "SELECT client_id, driver_license, full_name, passport_data, address, is_active FROM clients WHERE (full_name ILIKE %s OR address ILIKE %s)",
            (f'%{search_term}%', f'%{search_term}%')
        )
        return cursor.fetchall()
    except Exception as e:
        print(f"Ошибка при поиске клиентов: {e}")
        return []

def get_all_clients():
    """
    Получает всех клиентов (Read).
    :return: Список кортежей с данными клиентов
    """
    try:
        cursor.execute("SELECT client_id, driver_license, full_name, passport_data, address, is_active FROM clients")
        return cursor.fetchall()
    except Exception as e:
        print(f"Ошибка при получении списка клиентов: {e}")
        return []

def update_client(client_id, driver_license, full_name, passport_data, address) -> bool:
    """
    Обновляет данные существующего клиента (Update).
    :param client_id: ID клиента
    :param driver_license: Новый номер вод. удостоверения
    :param full_name: Новое ФИО
    :param passport_ Новые паспортные данные
    :param address: Новый адрес
    :return: True, если обновление успешно, иначе False
    """
    try:
        cursor.execute(
            "UPDATE clients SET driver_license = %s, full_name = %s, passport_data = %s, address = %s WHERE client_id = %s",
            (driver_license, full_name, passport_data, address, client_id)
        )
        conn.commit()
        return cursor.rowcount > 0
    except Exception as e:
        print(f"Ошибка при обновлении клиента: {e}")
        return False

def delete_client(client_id) -> bool:
    """
    Удаляет клиента из базы данных (Delete). Физическое удаление.
    :param client_id: ID клиента
    :return: True, если удаление успешно, иначе False
    """
    try:
        cursor.execute("DELETE FROM clients WHERE client_id = %s", (client_id,))
        conn.commit()
        return cursor.rowcount > 0
    except Exception as e:
        print(f"Ошибка при удалении клиента: {e}")
        return False