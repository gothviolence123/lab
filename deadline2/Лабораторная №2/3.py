s = input("Введите строку текста -> ")
marks = {".", ",", "!", "?", ":", ";"}

cnt_alpha = 0
cnt_num = 0
cnt_marks = 0
cnt_space = 0

for symbol in s:
    if symbol.isalpha():
        cnt_alpha += 1
    elif symbol.isdigit():
        cnt_num += 1
    elif symbol in marks:
        cnt_marks += 1
    elif symbol.isspace():
        cnt_space += 1

print("букв =", cnt_alpha)
print("цифр =", cnt_num)
print("знаков препинания =", cnt_marks)
print("пробелов =", cnt_space)
