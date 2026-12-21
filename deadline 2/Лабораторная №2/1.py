limit = int(input("Введите границу n -> "))
res = 0

for k in range(limit):
    res += k + 1

print("Сумма от 1 до n:", res)
