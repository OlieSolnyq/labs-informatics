import random

# настройки
SIZE = 5
MINES = 6

hidden_board = []
visible_board = []

for r in range(SIZE):
    hidden_row = []
    visible_row = []
    for c in range(SIZE):
        hidden_row.append('0')
        visible_row.append('#') 
    hidden_board.append(hidden_row)
    visible_board.append(visible_row)
    
mines_placed = 0
while mines_placed < MINES:
    r = random.randint(0, SIZE - 1)
    c = random.randint(0, SIZE - 1)
    if hidden_board[r][c] != '*':
        hidden_board[r][c] = '*'
        mines_placed += 1

# считаем цифры
for r in range(SIZE):
    for c in range(SIZE):
        if hidden_board[r][c] == '*':
            continue

        count = 0
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                nr = r + dr
                nc = c + dc
                if 0 <= nr < SIZE and 0 <= nc < SIZE:
                    if hidden_board[nr][nc] == '*':
                        count += 1
        hidden_board[r][c] = str(count)


# вывод поля
def print_board(board):
    print("\n  0 1 2 3 4")
    for r in range(SIZE):
        print(r, end=" ")
        for c in range(SIZE):
            print(board[r][c], end=" ")
        print()


game_over = False

while not game_over:
    print_board(visible_board)

    user_input = input("введите строку и столбец через пробел (например - 1 2): ")
    parts = user_input.split()
    r = int(parts[0])
    c = int(parts[1])

    if hidden_board[r][c] == '*':
        print("\n БАБАХ!!!1! (╯°□°）╯︵ ┻━┻ ")
        print_board(hidden_board)
        game_over = True
    else:
        if hidden_board[r][c] == '0':
            for dr in [-1, 0, 1]:
                for dc in [-1, 0, 1]:
                    nr = r + dr
                    nc = c + dc
                    if 0 <= nr < SIZE and 0 <= nc < SIZE:
                        visible_board[nr][nc] = hidden_board[nr][nc]
                
        else:
            visible_board[r][c] = hidden_board[r][c]

        closed_cells = 0
        for row in visible_board:
            for cell in row:
                if cell == '#':
                    closed_cells += 1

        if closed_cells == MINES:
            print("\n все мины найдены и количество конечностей не уменьшилось (＾▽＾)")
            print_board(hidden_board)
            game_over = True
