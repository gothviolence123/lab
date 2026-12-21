ch = input("Символ -> ")
h = int(input("Высота -> "))
w = int(input("Ширина -> "))

r = 1
while r <= h:
    c = 1
    line = ""
    while c <= w:
        if r in (1, h) or c in (1, w):
            line += ch
        else:
            line += " "
        c += 1
    print(line)
    r += 1
