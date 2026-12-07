size = int(input("Введите нечётное число n -> "))
grid = [[0] * size for _ in range(size)]

top, bottom = 0, size - 1
left, right = 0, size - 1
current = size * size

while current >= 1:
    for col in range(right, left - 1, -1):
        grid[top][col] = current
        current -= 1
    top += 1

    for row in range(top, bottom + 1):
        grid[row][left] = current
        current -= 1
    left += 1

    for col in range(left, right + 1):
        grid[bottom][col] = current
        current -= 1
    bottom -= 1

    for row in range(bottom, top - 1, -1):
        grid[row][right] = current
        current -= 1
    right -= 1

pad = len(str(size * size))
for line in grid:
    print(" ".join(str(x).rjust(pad) for x in line))
