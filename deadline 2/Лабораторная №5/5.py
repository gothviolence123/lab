math_students = {"Alice", "Bob", "Charlie", "David"}
physics_students = {"Bob", "David", "Eve", "Frank"}
cs_students = {"Alice", "Charlie", "Eve", "Grace"}

every_course = math_students.intersection(physics_students, cs_students)

only_math = math_students.difference(physics_students, cs_students)
only_phys = physics_students.difference(math_students, cs_students)
only_cs = cs_students.difference(math_students, physics_students)
single_course = only_math.union(only_phys, only_cs)

math_without_phys = math_students.difference(physics_students)
all_students = math_students.union(physics_students, cs_students)

print("Все три курса:", every_course)
print("Только один курс:", single_course)
print("Математика но не физика:", math_without_phys)
print("Всего студентов:", len(all_students))
