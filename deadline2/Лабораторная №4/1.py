grades = []

grades.append(4)
grades.append(5)
grades.append(4)
grades.append(3)
grades.append(5)

print("Текущие оценки:", grades)

del grades[0]
del grades[-1]

total = 0
for mark in grades:
    total += mark

avg_mark = total / len(grades)

print("Средний балл:", round(avg_mark, 2))
print("Итоговые оценки:", grades)
