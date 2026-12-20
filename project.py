import random
name_player1 = input("player 1: enter your name: ")
print(f"Hi {name_player1} Wellcom")
name_player2 = input("player 2: enter your name: ")
print(f"Hi {name_player2} Wellcom")
a = False
b = False
player1_score = []
player2_score = []
start = True

def win():
    global start, finish
    if sum(player1_score) >= 25:
        print(f"{name_player1} wins!")
        print("game over")
        start = False
        finish = False
    elif sum(player2_score) >= 25:
        print(f"{name_player2} wins!")
        print("game over")
        start = False
        finish = False

def start_play1():
    global a, b
    win()
    while start:
        dastoor = input(f"{name_player1}: press T to throw the dice: ").upper()
        if dastoor == "T":
            dice = random.randint(1, 6)
            if dice == 6:
                a = True
                print(f"Dice is {dice}. {name_player1} has entered the game. You get a prize!")
                play1()
            else:
                a = False
                if b:
                    print(f"Dice is {dice}. Failed!")
                    play2()
                else:
                    print(f"Dice is {dice}. Failed!")
                    start_play2()


def start_play2():
    global a, b
    win()
    while start:
        dastoor = input(f"{name_player2}: press T to throw the dice: ").upper()
        if dastoor == "T":
            dice = random.randint(1, 6)
            if dice == 6:
                b = True
                print(f"Dice is {dice}. {name_player2} has entered the game. You get a prize!")
                play2()
            else:
                b = False
                if a:
                    print(f"Dice is {dice}. Failed!")
                    play1()
                else:
                    print(f"Dice is {dice}. Failed!")
                    start_play1()


def play1():
    global start, finish
    win()
    while start:
        dastoor = input(f"{name_player1}: press T to throw dice: ").upper()
        if dastoor == "T":
            dice = random.randint(1, 6)
            player1_score.append(dice)
            if dice == 6:
                print(f"Dice is {dice}. You get a prize!")
                print(f"{name_player1} moves {dice} spaces.")
                print(f"{name_player1} is in {sum(player1_score)}th position")
                play1()
            else:
                print(f"{name_player1} moves {dice} spaces.")
                print(f"{name_player1} is in {sum(player1_score)}th position")
                if b:
                    play2()
                else:
                    start_play2()

def play2():
    global start, finish
    win()
    while start:
        dastoor = input(f"{name_player2}: press T to throw dice: ").upper()
        if dastoor == "T":
            dice = random.randint(1, 6)
            player2_score.append(dice)
            if dice == 6:
                print(f"Dice is {dice}. You get a prize!")
                print(f"{name_player2} moves {dice} spaces.")
                print(f"{name_player2} is in {sum(player2_score)}th position")
                play2()
            else:
                print(f"{name_player2} moves {dice} spaces.")
                print(f"{name_player2} is in {sum(player2_score)}th position")
                if a:
                    play1()
                else:
                    start_play1()


finish = True
while finish:
    game = input("press S to start the game or press E to exit the game: ").upper()
    if game == "S":
        start_play1()
    elif game == "E":
        print("game over!")
        finish = False