board = [' '] * 9
def print_board():
    print()
    for i in range(9):
        print('|'.join(board[i*3:(i+1)*3]))
        if i<2:
            print("---------")
    print()

def check_winner(b):
    wins = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    for a,b1,c in wins:
        if b[a] == b[b1] == b[c] and b[a] != ' ':
            return b[a]
    return None

def is_full(b):
    return ' ' not in b

def exhaustive(b,player):
    for i in range(9):
        if b[i] == ' ':
            b[i] = 'X'
            exhaustive(b, 'O' if player == 'X' else 'X')
            b[i] = ' '

def ai_move():
    for i in range(9):
        if board[i] == ' ':
            temp = board.copy()
            temp[i] = 'O'
            exhaustive(temp,'O')
            return i



while True:
    m = ai_move()
    board[m] = 'X'
    print_board()
    if check_winner(board):
        print("Winner:",check_winner(board))
        print_board()
        break
    if is_full(board):
        print("Draw")
        print_board()
        break

    pos = int(input("Enter the pos:"))
    if board[pos] != ' ':
        print("Invalid move")
        continue
    board[pos] = 'O'
    print_board()
    if check_winner(board):
        print("Winner:",check_winner(board))
        print_board()
        break
    if is_full(board):
        print("Draw")
        print_board()
        break

