import math

tokens = input("Введите первое число, оператор и второе число через пробел -> ").split()
val1 = float(tokens[0])
sign = tokens[1]
val2 = float(tokens[2])

if sign == "+":
    print("Результат:", val1 + val2)
elif sign == "-":
    print("Результат:", val1 - val2)
elif sign == "*":
    print("Результат:", val1 * val2)
elif sign == "/":
    if val2 == 0:
        print("Ошибка: деление на ноль")
    else:
        print("Результат:", val1 / val2)
elif sign == "%":
    if val2 == 0:
        print("Ошибка: деление на ноль")
    else:
        print("Результат:", val1 % val2)
elif sign == "//":
    if val2 == 0:
        print("Ошибка: деление на ноль")
    else:
        print("Результат:", val1 // val2)
elif sign == "**":
    print("Результат:", val1 ** val2)
elif sign == "%%":
    print("Результат:", (val1 * val2) / 100)
elif sign == "/**":
    if val1 < 0:
        print("Ошибка: отрицательное число под корнем")
    else:
        print("Результат:", math.sqrt(val1))
else:
    print("Неизвестный оператор")