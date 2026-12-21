from random import randint

secret = randint(1, 100)

while True:
    user_val = int(input("Ваш вариант числа (1-100) -> "))
    if user_val < secret:
        print("Больше")
    elif user_val > secret:
        print("Меньше")
    else:
        print("Угадал!")
        break
