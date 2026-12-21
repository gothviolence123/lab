source = input("Введите исходный текст -> ")
pair = input("Введите строку1 и строку2 через пробел -> ").split()

updated = source.replace(pair[0], pair[1])
print("Изменённый текст:", updated)