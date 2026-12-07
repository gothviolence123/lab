raw = input("Введите три целых числа через пробел -> ").split()
n1, n2, n3 = int(raw[0]), int(raw[1]), int(raw[2])

prod1 = n1 * n2
prod2 = n2 * n3
prod3 = n3 * n1

val1 = prod1 ** 4
val2 = prod2 % prod3
val3 = prod3 // prod1

total_sum = val1 + val2 + val3

print("n1 * n2 =", prod1)
print("n2 * n3 =", prod2)
print("n3 * n1 =", prod3)
print("prod1 ** 4 =", val1)
print("prod2 % prod3 =", val2)
print("prod3 // prod1 =", val3)
print("Сумма итоговых переменных =", total_sum)