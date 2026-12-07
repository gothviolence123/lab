stall = {
    "яблоки": 5,
    "бананы": 3,
    "апельсины": 10,
    "арбузы": 33
}

for item in stall:
    print("За прилавком есть", stall[item], item)

stall["яблоки"] = stall["яблоки"] - 2
stall["арбузы"] = 0

print("===============================")
for item in stall:
    print("За прилавком осталось", stall[item], item)
