value = int(input("Введите целое положительное число -> "))
digits_sum = 0

while value != 0:
    value, rem = divmod(value, 10)
    digits_sum += rem

print("Сумма цифр:", digits_sum)