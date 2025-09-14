from db.connection import create_db_and_tables
from controllers.client_controller import add_client, get_client_by_license, search_clients_by_name_or_address, get_all_clients, update_client, delete_client
from models.client import ClientCreate, ClientUpdate
from views.client_view import input_client_data, input_client_id, show_add_client_result, show_update_client_result, show_delete_client_result, show_clients, show_client_details

def main():
    create_db_and_tables()
    print("База данных инициализирована.")

    while True:
        print("АРМ Менеджера по прокату автомобилей (CRUD для клиентов)")
        print("1. Добавить нового клиента (Create)")
        print("2. Найти клиента по номеру вод. удостоверения (Read)")
        print("3. Поиск клиентов по ФИО или адресу (Read)")
        print("4. Показать всех клиентов (Read)")
        print("5. Обновить данные клиента (Update)")
        print("6. Удалить клиента (Delete)")
        print("7. Выход")
        
        choice = input("Выберите действие: ")

        if choice == "1":
            driver_license, full_name, passport_data, address = input_client_data()
            client_data = ClientCreate(
                driver_license=driver_license,
                full_name=full_name,
                passport_data=passport_data,
                address=address
            )
            success = add_client(client_data)
            show_add_client_result(success)

        elif choice == "2":
            license_number = input("Введите номер водительского удостоверения: ")
            client = get_client_by_license(license_number)
            show_client_details(client)

        elif choice == "3":
            search_term = input("Введите фрагмент ФИО или адреса для поиска: ")
            clients = search_clients_by_name_or_address(search_term)
            show_clients(clients)

        elif choice == "4":
            clients = get_all_clients()
            show_clients(clients)

        elif choice == "5":
            client_id = input_client_id()
            driver_license, full_name, passport_data, address = input_client_data()
            client_data = ClientUpdate(
                full_name=full_name,
                passport_data=passport_data,
                address=address
            )
            success = update_client(client_id, client_data)
            show_update_client_result(success)

        elif choice == "6":
            client_id = input_client_id()
            success = delete_client(client_id)
            show_delete_client_result(success)

        elif choice == "7":
            print("Выход из программы. До свидания!")
            break

        else:
            print("Неверный выбор. Пожалуйста, попробуйте снова.")

if __name__ == "__main__":
    main()