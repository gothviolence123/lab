phrase = input("Введите строку -> ")
bad_letters = set("аеёиоуыэюяaeiouyАЕЁИОУЫЭЮЯAEIOUY")
ans = []
pos = 0

while pos < len(phrase):
    if phrase[pos] not in bad_letters:
        ans.append(phrase[pos])
    pos += 1

print("".join(ans))
