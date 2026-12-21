words_dict = {}
marks = ".,!?:;-—()\"'"

print("Вводите строки текста (пустая строка завершит ввод):")
while True:
    row = input()
    if not row:
        break
    
    cleaned_row = "".join(c for c in row.lower() if c not in marks)
    for w in cleaned_row.split():
        if w in words_dict:
            words_dict[w] += 1
        else:
            words_dict[w] = 1

print("Статистика слов:", words_dict)
