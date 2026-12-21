total_items = int(input("Сколько чисел вы хотите ввести? "))
data = []

for step in range(total_items):
    val = float(input(f"Введите число {step + 1}: "))
    data.append(val)

hi = data[0]
lo = data[0]
s_total = 0

for item in data:
    if item > hi:
        hi = item
    if item < lo:
        lo = item
    s_total += item

mean_val = s_total / total_items
greater_cnt = 0

for item in data:
    if item > mean_val:
        greater_cnt += 1

print("\nРезультаты:")
print(f"Максимальное: {hi:g}")
print(f"Минимальное: {lo:g}")
print(f"Среднее: {mean_val}")
print(f"Чисел больше среднего: {greater_cnt}")
