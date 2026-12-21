phone_book = {
    "Дмитрий": "+79123456789",
    "Елена": "+79229876543",
    "Сергей": "+79051122334",
    "Ольга": "+79165554433"
}

while True:
    print("\n--- Телефонная книга ---")
    print("1 - показать все контакты")
    print("2 - Добавить контакт")
    print("3 - Удалить контакт")
    print("4 - Выйти")
    
    cmd = input("Выберите пункт меню -> ")
    
    if cmd == "1":
        for person in phone_book:
            print(f"{person}: {phone_book[person]}")
            
    elif cmd == "2":
        person = input("Введите имя нового контакта -> ")
        if person in phone_book:
            print("Контакт с подобным именем уже есть!")
        else:
            number = input("Введите номер телефона -> ")
            phone_book[person] = number
            print("Запись успешно сохранена.")
            
    elif cmd == "3":
        person = input("Введите имя для удаления -> ")
        if person in phone_book:
            phone_book.pop(person)
            print("Контакт удалён.")
        else:
            print("Такого контакта не существует.")
            
    elif cmd == "4":
        exit()
    else:
        print("Ошибка: введите цифру от 1 до 4.")
