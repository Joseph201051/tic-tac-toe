from random import randint

def ai(available, board, checkwin, depth, player):
    for x in available:
        board1 = board.copy()
        board1[x] = player
        if checkwin(board1) == True:
            print("win found")
            board[x] = player
            return
    board[available[randint(0,len(available) - 1)]] = player
