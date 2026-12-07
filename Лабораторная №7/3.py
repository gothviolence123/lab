content = input("Введите исходный текст -> ")
query = input("Введите искомое слово -> ")

if query in content:
    qty = content.count(query)
    print("Слово найдено в тексте. Количество вхождений:", qty)
else:
    print("Данное слово отсутствует в тексте")