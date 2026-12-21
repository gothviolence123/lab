sentence = input("Введите текст -> ")
target = input("Введите слово для поиска -> ")

print("Количество совпадений:", sentence.count(target))
print("Индекс первого вхождения:", sentence.find(target))
print("Текст после удаления слова:", sentence.replace(target, ""))