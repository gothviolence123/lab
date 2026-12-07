raw = input("Введите текст -> ").lower()
clean_str = ""

for ch in raw:
    if ch.isalpha() or ch.isspace():
        clean_str += ch

words_set = set(clean_str.split())
long_set = set()

for w in words_set:
    if len(w) > 5:
        long_set.add(w)

keywords = {"python", "programming"}
found_kw = bool(words_set.intersection(keywords))

print("\nУникальные слова:", len(words_set))
print("Длинные слова:", long_set)
print("Найдены ключевые слова:", found_kw)
