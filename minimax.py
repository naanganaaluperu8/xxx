from scipy.stats import scoreatpercentile

board = [' '] * 9
def print_borad():
    print()
    for i in range(9):
        print('|'.join(board[i*3:(i+1)*3]))
        if i <2:
            print("---------")
    print()

def check_winner(b):
    wins = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)
    ]
    for a,b1,c in wins:
        if b[a] == b[b1] == b[c] and b[a] != ' ':
            return b[a]
    return None
def is_full(b):
    return " " not in b

def minimax(b,ismax):
    winner = check_winner(b)

    if winner == 'X':
        return 1
    elif winner == 'O':
        return -1
    elif is_full(b):
        return 0

    if ismax:
        best = -999

        for i in range(9):
            if b[i] == ' ':
                b[i] = 'X'
                score =  minimax(b,False)
                b[i] = ' '
                best = max(best,score)
        return best

    else:
        best = 999
        for i in range(9):
            if b[i] == ' ':
                b[i] = 'O'
                score = minimax(b,True)
                b[i] = ' '
                best = min(best,score)
        return best

def ai_move():
    best_score = -999
    move = -1

    for i in range(9):
        if board[i] == ' ':
            board[i] = 'X'
            score = minimax(board,False)
            board[i] = ' '
            if score > best_score:
                best_score = score
                move  = i

    return move

