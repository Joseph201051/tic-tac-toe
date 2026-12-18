from random import randint
from time import sleep
import ai
depth = 1
print("Would you like to play first or second? 1 = first, 2 = second")
if int(input()) == 1:
    turn = "X"
else:
    turn = "O"
running = True
#print(randint(1,10))
lisst = {1 : "1", 2 : "2", 3 : "3", 4 : "4", 5 : "5", 6 : "6", 7 : "7", 8 : "8", 9 : "9"}
def printboard():
    print(lisst[1], "|", lisst[2], "|", lisst[3])
    print(lisst[4], "|", lisst[5], "|", lisst[6])
    print(lisst[7], "|", lisst[8], "|", lisst[9])
printboard()

def available():
    table = []
    if lisst[1] != "X" and lisst[1] != "O":
        table.append(1)
    if lisst[2] != "X" and lisst[2] != "O":
        table.append(2)
    if lisst[3] != "X" and lisst[3] != "O":
        table.append(3)
    if lisst[4] != "X" and lisst[4] != "O":
        table.append(4)
    if lisst[5] != "X" and lisst[5] != "O":
        table.append(5)
    if lisst[6] != "X" and lisst[6] != "O":
        table.append(6)
    if lisst[7] != "X" and lisst[7] != "O":
        table.append(7)
    if lisst[8] != "X" and lisst[8] != "O":
        table.append(8)
    if lisst[9] != "X" and lisst[9] != "O":
        table.append(9)
    return(table)

def checkwin(lisst):
    if lisst[1] == lisst[2] == lisst[3]:
        print("win for", lisst[1])
        printboard()
        return True
    if lisst[4] == lisst[5] == lisst[6]:
        print("win for", lisst[4])
        printboard()
        return True
    if lisst[7] == lisst[8] == lisst[9]:
        print("win for", lisst[7])
        printboard()
        return True
    if lisst[1] == lisst[4] == lisst[7]:
        print("win for", lisst[1])
        printboard()
        return True
    if lisst[2] == lisst[5] == lisst[8]:
        print("win for", lisst[2])
        printboard()
        return True
    if lisst[3] == lisst[6] == lisst[9]:
        print("win for", lisst[3])
        printboard()
        return True
    if lisst[1] == lisst[5] == lisst[9]:
        print("win for", lisst[1])
        printboard()
        return True
    if lisst[3] == lisst[5] == lisst[7]:
        print("win for", lisst[3])
        printboard()
        return True
    return False

while running == True:
    if turn == "X":
        if len(available()) == 0:
            running = False
        #player = "X"
        #move = ai.ai(available(), lisst, checkwin, depth, player)
        #move
        #printboard()
        #turn = "O"
        #sleep(1)
        #if checkwin(lisst) == True:
        #    running = False
        else:
            print("what do you want to turn into X")
            num = int(input())
            if lisst[num] == "X" or lisst[num] == "O":
                print("Non")
            else:
                lisst[num] = "X"
                turn = "O"
                if checkwin(lisst) == True:
                    running = False
    else:
        player = "O"
        move = ai.ai(available(), lisst, checkwin, depth, player)
        move
        printboard()
        turn = "X"
        if checkwin(lisst) == True:
            running = False
        #table = available()
        #lisst[table[randint(0,len(table) - 1)]] = "O"
        #printboard()
        #print("Response played")
        #turn = "X"
        #if checkwin() == True:
             # running = False


        
        #print("what do you want to turn into O")
        #num = int(input())
        #if lisst[num] == "X" or lisst[num] == "O":
            #print("Non")
        #else:
            #lisst[num] = "O"
            #printboard()
            #turn = "X"
            #if checkwin() == True:
                #running = False

print("type anything to terminate")
input()
