def my_range(start, end, step=1):
    if step == 0:
        raise ValueError("Шаг не может быть равен нулю")

    current = start
    if step > 0:
        while current < end:
            yield current
            current += step
    else:
        while current > end:
            yield current
            current += step


if __name__ == "__main__":
    for i in my_range(1, 3, 0.5):
        print(i)
