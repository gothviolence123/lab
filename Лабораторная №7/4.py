yr = int(input("Введите год -> "))

if yr % 400 == 0:
    print("Год високосный")
elif yr % 100 == 0:
    print("Год не високосный")
elif yr % 4 == 0:
    print("Год високосный")
else:
    print("Год не високосный")