move = input("Укажите направление (left, right, straight, back) -> ").strip().lower()

if move == "left":
    print("Иду влево")
elif move == "right":
    print("Иду вправо")
elif move == "straight":
    print("Иду прямо")
elif move == "back":
    print("Иду назад")
else:
    print("Неправильное направление")