levels = int(input("Укажите высоту пирамиды -> "))

for row in range(1, levels + 1):
    padding = " " * (levels - row)
    left_part = ""
    right_part = ""
    for x in range(1, row + 1):
        left_part += str(x)
    for y in range(row - 1, 0, -1):
        right_part += str(y)
    print(padding + left_part + right_part)
