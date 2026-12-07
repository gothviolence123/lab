line = input("Введите текст -> ")
bounds = input("Введите начальный и конечный номер символа через пробел -> ").split()

left = int(bounds[0]) - 1
right = int(bounds[1])

print(line[left:right])