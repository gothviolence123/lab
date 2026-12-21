print("Введите текст (для завершения оставьте строку пустой):")
collected = []

while True:
    s = input()
    if s == "":
        break
    collected.append(s)

raw_text = " ".join(collected).lower()
clean_chars = []

for ch in raw_text:
    if ch.isalnum() or ch.isspace():
        clean_chars.append(ch)

word_list = "".join(clean_chars).split()

if len(word_list) > 0:
    max_w = word_list[0]
    min_w = word_list[0]
    letters_sum = 0
    freq_map = {}

    for w in word_list:
        if len(w) > len(max_w):
            max_w = w
        if len(w) < len(min_w):
            min_w = w
        letters_sum += len(w)
        freq_map[w] = freq_map.get(w, 0) + 1

    avg_len = letters_sum / len(word_list)
    top_five = sorted(freq_map.items(), key=lambda pair: pair[1], reverse=True)[:5]

    print("Самое длинное слово:", max_w)
    print("Самое короткое слово:", min_w)
    print(f"Средняя длина: {avg_len:.1f}")
    print("Топ-5 слов:", top_five)
else:
    print("Слова не найдены.")
