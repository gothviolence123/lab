def sum_numbers(*args: float) -> float:
    """Подсчитывает общую сумму переданных числовых значений.

    Args:
        *args: Произвольное количество чисел (целых или с плавающей точкой).

    Returns:
        Итоговая сумма всех аргументов.
    """
    total = 0
    for num in args:
        total += num
    return total

print(sum_numbers(4, 8, 15, 16, 23))
