students = [
    ("Дмитрий", 21, 4.4),
    ("Ольга", 19, 4.9),
    ("Алексей", 23, 4.1),
    ("Наталья", 20, 4.6),
    ("Сергей", 22, 4.7)
]

print("Студенты старше 20 лет:")
for item in students:
    if item[1] > 20:
        print(f"- {item[0]} ({item[1]}), средний балл: {item[2]}")

top_student = students[0]
for item in students:
    if item[2] > top_student[2]:
        top_student = item

print(f"\nЛучший студент: {top_student[0]}, средний балл: {top_student[2]}")

students.sort()
print("\nОтсортированный список по имени:")
for item in students:
    print(f"- {item[0]}, возраст: {item[1]}, балл: {item[2]}")
