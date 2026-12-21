def flat_gen(nested_list):
    for sublist in nested_list:
        yield from sublist


flat_generator = flat_gen


if __name__ == "__main__":
    matrix = [
        list(range(1, 4)),
        list(range(4, 6)),
        list(range(6, 10)),
    ]

    for num in flat_generator(matrix):
        print(num, end=" ")
