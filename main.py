
import os

folder = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(folder, "contacts.txt")


def main():
    contacts = load_contacts()

    while True:
        print("""Выберите:
        \n1. Добавить контакт
        \n2. Найти контакт
        \n3. Удалить контакт
        \n4. Обновить контакт
        \n5. Посмотреть контакты
        \n6. Выйти
        """)

        choice = input("Введите число: ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            search_contact(contacts)
        elif choice == "3":
            delete_contact(contacts)
        elif choice == "4":
            update_contact(contacts)
        elif choice == "5":
            show_contacts(contacts)
        elif choice == "6":
            break
        else:
            print("Неправильное число!")


def load_contacts():
    contacts = []

    try:
        file = open(file_path, "r", encoding="utf-8")

        for line in file:
            data = line.strip().split(";")

            if len(data) == 3:
                contact = {
                    "name": data[0],
                    "phone": data[1],
                    "email": data[2]
                }
                contacts.append(contact)

        file.close()

    except FileNotFoundError:
        pass

    return contacts


def save_contacts(contacts):
    file = open(file_path, "w", encoding="utf-8")

    for contact in contacts:
        name = contact["name"]
        phone = contact["phone"]
        email = contact["email"]

        file.write(name + ";" + phone + ";" + email + "\n")

    file.close()


def add_contact(contacts):
    name = input("Введите имя: ")
    phone = input("Введите телефон: ")
    email = input("Введите email: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(contact)
    save_contacts(contacts)
    print("Контакт добавлен")


def search_contact(contacts):
    name = input("Введите имя для поиска: ")
    found = False

    for contact in contacts:
        if name.lower() in contact["name"].lower():
            print_contact(contact)
            found = True

    if not found:
        print("Контакт не найден")


def delete_contact(contacts):
    name = input("Введите имя для удаления: ")

    for contact in contacts:
        if name.lower() == contact["name"].lower():
            contacts.remove(contact)
            save_contacts(contacts)
            print("Контакт удален")
            return

    print("Контакт не найден")


def update_contact(contacts):
    name = input("Введите имя контакта: ")

    for contact in contacts:
        if name.lower() == contact["name"].lower():
            contact["name"] = input("Новое имя: ")
            contact["phone"] = input("Новый телефон: ")
            contact["email"] = input("Новый email: ")

            save_contacts(contacts)
            print("Контакт обновлен")
            return

    print("Контакт не найден")


def print_contact(contact):
    print("Имя:", contact["name"])
    print("Телефон:", contact["phone"])
    print("Email:", contact["email"])


def show_contacts(contacts):
    if len(contacts) == 0:
        print("Список контактов пуст")
    else:
        for contact in contacts:
            print_contact(contact)


main()
