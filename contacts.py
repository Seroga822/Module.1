import os

FILE_NAME = "contacts.txt"


def load_contacts():
    contacts = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            for line in f:
                name, phone, email = line.strip().split(";")
                contacts.append({"name": name, "phone": phone, "email": email})
    return contacts


def add_contact(contacts):
    name = input("Введите имя: ")
    while True:
        phone = input("Введите телефон (12 цифр): ")
        if phone.isdigit() and len(phone) == 12:
            break
        else:
            print("Error Телефон должен состоять из 12 цифр.")
    while True:
        email = input("Введите email: ")
        if "@" in email:
            break
        else:
            print("Error Email должен содержать @")

    contact = {"name": name, "phone": phone, "email": email}
    contacts.append(contact)

    with open(FILE_NAME, "a", encoding="utf-8") as f:
        f.write(f"{contact['name']};{contact['phone']};{contact['email']}\n")

    print("Контакт добавлен и сохранён!")


def show_contacts(contacts):
    if not contacts:
        print("Нет сохранённых контактов")
        return
    for i, c in enumerate(contacts, start=1):
        print(f"{i}. {c['name']} | {c['phone']} | {c['email']}")


def search_contact(contacts):
    query = input("Введите имя или телефон для поиска: ")
    results = [c for c in contacts if query in c["name"]
               or query in c["phone"]]
    if results:
        for c in results:
            print(f"{c['name']} | {c['phone']} | {c['email']}")
    else:
        print("Контакт не найден")


def delete_contact(contacts):
    show_contacts(contacts)
    num = int(input("Введите номер контакта для удаления: "))
    if 1 <= num <= len(contacts):
        deleted = contacts.pop(num-1)
        with open(FILE_NAME, "w", encoding="utf-8") as f:
            for c in contacts:
                f.write(f"{c['name']};{c['phone']};{c['email']}\n")
        print(f"Контакт {deleted['name']} удалён")
    else:
        print("Неверный номер")


def update_contact(contacts):
    show_contacts(contacts)
    num = int(input("Введите номер контакта для изменения: "))
    if 1 <= num <= len(contacts):
        contact = contacts[num-1]
        print("Оставьте поле пустым если не хотите менять значение")

        new_name = input(f"Новое имя ({contact['name']}): ") or contact['name']

        new_phone = input(f"Новый телефон ({contact['phone']}): ")
        if not (new_phone.isdigit() and len(new_phone) == 12):
            new_phone = contact['phone']

        new_email = input(f"Новый email ({contact['email']}): ")
        if "@" not in new_email:
            new_email = contact['email']

        contacts[num-1] = {"name": new_name,
                           "phone": new_phone, "email": new_email}

        with open(FILE_NAME, "w", encoding="utf-8") as f:
            for c in contacts:
                f.write(f"{c['name']};{c['phone']};{c['email']}\n")

        print("Контакт обновлён")
    else:
        print("Неверный номер")


def main():
    contacts = load_contacts()
    while True:
        print("Меню:")
        print("1. Добавить контакт")
        print("2. Показать все контакты")
        print("3. Поиск контакта")
        print("4. Удалить контакт")
        print("5. Обновить контакт")
        print("0. Выход")

        choice = input("Выберите пункт: ")
        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            show_contacts(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            update_contact(contacts)
        elif choice == "0":
            print("Выход")
            break
        else:
            print("плохой выбор!")


if __name__ == "__main__":
    main()
