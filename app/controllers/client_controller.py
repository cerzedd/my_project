from sqlmodel import select
from db.connection import get_session
from models.client import Client, ClientCreate, ClientUpdate
from typing import List, Optional

def add_client(client_data: ClientCreate) -> bool:
    """
    Добавляет нового клиента в базу данных.
    :param client_data: Данные для создания клиента
    :return: True, если успешно, иначе False
    """
    try:
        with next(get_session()) as session:
            new_client = Client.from_orm(client_data)
            session.add(new_client)
            session.commit()
            session.refresh(new_client)
            return True
    except Exception as e:
        print(f"Ошибка при добавлении клиента: {e}")
        return False

def get_client_by_license(license_number: str) -> Optional[Client]:
    """
    Находит клиента по номеру водительского удостоверения.
    :param license_number: Номер вод. удостоверения
    :return: Объект Client или None
    """
    try:
        with next(get_session()) as session:
            statement = select(Client).where(Client.driver_license == license_number)
            result = session.exec(statement).first()
            return result
    except Exception as e:
        print(f"Ошибка при поиске клиента: {e}")
        return None

def search_clients_by_name_or_address(search_term: str) -> List[Client]:
    """
    Ищет клиентов по фрагментам ФИО или адреса.
    :param search_term: Строка для поиска
    :return: Список объектов Client
    """
    try:
        with next(get_session()) as session:
            statement = select(Client).where(
                (Client.full_name.ilike(f'%{search_term}%')) | (Client.address.ilike(f'%{search_term}%'))
            )
            results = session.exec(statement).all()
            return list(results)
    except Exception as e:
        print(f"Ошибка при поиске клиентов: {e}")
        return []

def get_all_clients() -> List[Client]:
    """
    Получает всех клиентов.
    :return: Список объектов Client
    """
    try:
        with next(get_session()) as session:
            statement = select(Client)
            results = session.exec(statement).all()
            return list(results)
    except Exception as e:
        print(f"Ошибка при получении списка клиентов: {e}")
        return []

def update_client(client_id: int, client_data: ClientUpdate) -> bool:
    """
    Обновляет данные существующего клиента.
    :param client_id: ID клиента
    :param client_data: Данные для обновления
    :return: True, если успешно, иначе False
    """
    try:
        with next(get_session()) as session:
            client = session.get(Client, client_id)
            if not client:
                return False
            for key, value in client_data.dict(exclude_unset=True).items():
                setattr(client, key, value)
            session.add(client)
            session.commit()
            return True
    except Exception as e:
        print(f"Ошибка при обновлении клиента: {e}")
        return False

def delete_client(client_id: int) -> bool:
    """
    Удаляет клиента из базы данных.
    :param client_id: ID клиента
    :return: True, если успешно, иначе False
    """
    try:
        with next(get_session()) as session:
            client = session.get(Client, client_id)
            if not client:
                return False
            session.delete(client)
            session.commit()
            return True
    except Exception as e:
        print(f"Ошибка при удалении клиента: {e}")
        return False