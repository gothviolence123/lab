import random

field = [[' ', ' ', ' '],
         [' ', ' ', ' '],
         [' ', ' ', ' ']]

def show_field():
    print("\n   0  1  2")
    for r in range(3):
        line = []
        for c in range(3):
            line.append('_' if field[r][c] == ' ' else field[r][c])
        print(f"{r}  {'  '.join(line)}")
    print()

def has_winner(sym):
    win_lines = [
        [(0, 0), (0, 1), (0, 2)],
        [(1, 0), (1, 1), (1, 2)],
        [(2, 0), (2, 1), (2, 2)],
        [(0, 0), (1, 0), (2, 0)],
        [(0, 1), (1, 1), (2, 1)],
        [(0, 2), (1, 2), (2, 2)],
        [(0, 0), (1, 1), (2, 2)],
        [(0, 2), (1, 1), (2, 0)]
    ]
    for line in win_lines:
        if field[line[0][0]][line[0][1]] == sym and \
           field[line[1][0]][line[1][1]] == sym and \
           field[line[2][0]][line[2][1]] == sym:
            return True
    return False

def board_full():
    for r in range(3):
        for c in range(3):
            if field[r][c] == ' ':
                return False
    return True

game_type = input("Режим игры (1 - вдвоём, 2 - с компьютером) -> ")
turn = 'X'

while True:
    show_field()
    
    if game_type == "2" and turn == 'O':
        empty = []
        for r in range(3):
            for c in range(3):
                if field[r][c] == ' ':
                    empty.append((r, c))
        row, col = random.choice(empty)
        print(f"Компьютер (O) сходил: {row},{col}")
    else:
        coords = input(f"Ход игрока {turn}: ")
        parts = coords.replace(",", " ").split()
        if len(parts) != 2 or not (parts[0].isdigit() and parts[1].isdigit()):
            print("Введите две координаты от 0 до 2 (например: 1,1).")
            continue
        row, col = int(parts[0]), int(parts[1])
        if row < 0 or row > 2 or col < 0 or col > 2:
            print("Выход за границы поля!")
            continue
        if field[row][col] != ' ':
            print("Клетка занята, выберите другую!")
            continue

    field[row][col] = turn

    if has_winner(turn):
        show_field()
        print(f"Победа игрока {turn}!")
        break

    if board_full():
        show_field()
        print("Игра окончена вничью!")
        break

    turn = 'O' if turn == 'X' else 'X'
