pwd_first = input("Создайте пароль -> ")
pwd_second = input("Повторите пароль -> ")

if pwd_first == pwd_second:
    attempt = input("Введите пароль для входа -> ")
    if attempt == pwd_first:
        print("Access")
    else:
        print("Denied")
else:
    print("Ошибка: введённые пароли не совпадают")