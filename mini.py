# Initialize board
board = [' '] * 9

def print_board():
    for i in range(3):
        print("|".join(board[i*3:(i+1)*3]))
        if i < 2:
            print("-----")
    print()

def check_winner(b):
    wins = [(0,1,2),(3,4,5),(6,7,8),
            (0,3,6),(1,4,7),(2,5,8),
            (0,4,8),(2,4,6)]
    for a, b1, c in wins:
        if b[a] == b[b1] == b[c] and b[a] != ' ':
            return b[a]
    return None

def is_full(b):
    return ' ' not in b

# Minimax with depth
def minimax(b, depth, is_max):
    winner = check_winner(b)

    if winner == 'X':
        return 10 - depth   # faster win is better
    if winner == 'O':
        return depth - 10   # slower loss is better
    if is_full(b):
        return 0

    if is_max:
        best = float('-inf')
        for i in range(9):
            if b[i] == ' ':
                b[i] = 'X'
                score = minimax(b, depth + 1, False)
                b[i] = ' '
                best = max(best, score)
        return best
    else:
        best = float('inf')
        for i in range(9):
            if b[i] == ' ':
                b[i] = 'O'
                score = minimax(b, depth + 1, True)
                b[i] = ' '
                best = min(best, score)
        return best

# AI move
def ai_move():
    best_score = float('-inf')
    move = -1

    for i in range(9):
        if board[i] == ' ':
            board[i] = 'X'
            score = minimax(board, 0, False)
            board[i] = ' '
            if score > best_score:
                best_score = score
                move = i

    return move

# Game start
print("TIC-TAC-TOE (UNBEATABLE AI)")
print("AI = X | Player = O")
print("Positions:\n0 1 2\n3 4 5\n6 7 8\n")

print_board()

while True:
    # AI move
    m = ai_move()
    board[m] = 'X'
    print("AI played:", m)
    print_board()

    winner = check_winner(board)
    if winner:
        print("Winner:", winner)
        break
    if is_full(board):
        print("Draw")
        break

    # Human move
    try:
        pos = int(input("Enter the pos (0-8): "))
        if pos < 0 or pos > 8 or board[pos] != ' ':
            print("Invalid move")
            continue
    except:
        print("Enter a valid number")
        continue

    board[pos] = 'O'
    print_board()

    winner = check_winner(board)
    if winner:
        print("Winner:", winner)
        break
    if is_full(board):
        print("Draw")
        break