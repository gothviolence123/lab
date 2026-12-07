ch = input("Символ -> ")
h = int(input("Высота -> "))
w = int(input("Ширина -> "))

r = 1
while r <= h:
    c = 1
    line = ""
    while c <= w:
        line += ch
        c += 1
    print(line)
    r += 1
