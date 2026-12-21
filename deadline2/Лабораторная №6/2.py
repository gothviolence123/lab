def simple_calculator(x, y, sign):
    match sign:
        case '+':
            return x + y
        case '-':
            return x - y
        case '*':
            return x * y
        case '/':
            return x / y if y != 0 else "Ошибка: деление на ноль"
        case _:
            return "Некорректный знак операции"

ans = simple_calculator(24, 6, '/')
print(ans)
