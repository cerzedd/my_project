def input_client_data() -> tuple[str, str, str, str]:
    """
    Запрашивает у пользователя данные для нового клиента.
    :return: Кортеж (вод. удостоверение, ФИО, паспорт, адрес)
    """
    driver_license = input("Введите номер водительского удостоверения (NNNNNN-YY): ")
    full_name = input("Введите ФИО: ")
    passport_data = input("Введите паспортные данные: ")
    address = input("Введите адрес: ")
    return driver_license, full_name, passport_data, address

def input_client_id() -> int:
    """
    Запрашивает у пользователя ID клиента.
    :return: ID клиента
    """
    while True:
        try:
            client_id = int(input("Введите ID клиента: "))
            return client_id
        except ValueError:
            print("Пожалуйста, введите корректный числовой ID.")

def show_add_client_result(success: bool):
    """
    Выводит сообщение о результате добавления клиента.
    :param success: Результат операции
    """
    if success:
        print("Клиент успешно добавлен!")
    else:
        print("Ошибка при добавлении клиента.")

def show_update_client_result(success: bool):
    """
    Выводит сообщение о результате обновления клиента.
    :param success: Результат операции
    """
    if success:
        print("Данные клиента успешно обновлены!")
    else:
        print("Ошибка при обновлении клиента или клиент с таким ID не найден.")

def show_delete_client_result(success: bool):
    """
    Выводит сообщение о результате удаления клиента.
    :param success: Результат операции
    """
    if success:
        print("Клиент успешно удален!")
    else:
        print("Ошибка при удалении клиента или клиент с таким ID не найден.")

def show_clients(clients):
    """
    Выводит список всех клиентов.
    :param clients: Список кортежей с данными клиентов
    """
    if not clients:
        print("Нет зарегистрированных клиентов.")
        return

    print("\n Список всех клиентов:")
    for client in clients:
        status = "Активен" if client[5] else "Неактивен"
        print(f"ID: {client[0]}, Вод. удост.: {client[1]}, ФИО: {client[2]}, Адрес: {client[4]}, Статус: {status}")

def show_client_details(client):
    """
    Выводит подробную информацию о клиенте.
    :param client: Кортеж с данными клиента
    """
    if client is None:
        print("Клиент не найден.")
    else:
        print(f"\n Подробная информация о клиенте (ID: {client[0]}):")
        print(f"   Вод. удостоверение: {client[1]}")
        print(f"   ФИО: {client[2]}")
        print(f"   Паспортные данные: {client[3]}")
        print(f"   Адрес: {client[4]}")
        print(f"   Статус: {'Активен' if client[5] else 'Неактивен'}")