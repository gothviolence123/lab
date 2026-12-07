s_name, f_name, p_name = input("Введите ФИО через пробел -> ").split()
clean_fio = f"{s_name.capitalize()} {f_name.capitalize()} {p_name.capitalize()}"

print("Добро пожаловать", clean_fio)