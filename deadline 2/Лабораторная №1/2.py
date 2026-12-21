counter = 0

while True:
    n = int(input("Введите число (0 для остановки) -> "))
    if n == 0:
        break
    counter += 1

print("Количество чисел до нуля:", counter)
