from random import randint

def ai(available, board, checkwin, player):
    bad = []
    if player == "O":
        enemy = "X"
    else:
        enemy = "O"
    for x in available:
        avail = available.copy()
        board1 = board.copy()
        board1[x] = player
        if checkwin(board1) == True:
            board[x] = player
            return
        avail.remove(x)
        for y in avail:
            board1 = board.copy()
            board1[y] = enemy
            if checkwin(board1) == True:
                bad.append(x)
    c = list(set(available) - set(bad))
    if not c:
        board[available[randint(0,len(available) - 1)]] = player
    else:
        board[c[randint(0,len(c) - 1)]] = player
    return
