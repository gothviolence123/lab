user_line = input("Введите произвольную строку -> ").lower()
freq = {}

for ch in user_line:
    if ch in freq:
        freq[ch] += 1
    else:
        freq[ch] = 1

print(freq)
