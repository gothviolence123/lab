nums = [17, 42, 83, 6, 55, 90, 31, 64, 19, 78]

evens = []
over_fifty = []

for val in nums:
    if val % 2 == 0:
        evens.append(val)
    if val > 50:
        over_fifty.append(val)

print("Исходный набор чисел:", nums)
print("Только чётные числа:", evens)
print("Числа больше 50:", over_fifty)
