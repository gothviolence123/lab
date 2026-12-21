raw_str = input("Введите фразу -> ")
cleaned = "".join(raw_str.lower().split())

reversed_str = ""
idx = len(cleaned) - 1

while idx >= 0:
    reversed_str += cleaned[idx]
    idx -= 1

if cleaned == reversed_str:
    print("Да, это палиндром")
else:
    print("Нет, это не палиндром")
