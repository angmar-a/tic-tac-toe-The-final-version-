from src.player import Human
from src.game import Game
from src.ai import AI
import random
import time 

def prompt_choice(prompt, choices):
    choices_lower = {c.lower(): c for c in choices}
    while True:
        ans = input(f"{prompt} {choices} > ").strip().lower()
        if ans in choices_lower:
            return ans
        print(f"Please choose one of {choices}.")

def prompt_yes_no(prompt):
    while True:
        ans = input(f"{prompt} [y/n] > ").strip().lower()
        if ans in {"y","yes"}: return True
        if ans in {"n","no"}: return False
        print("Type y or n.")

def choose_marks(p1_name="Player 1", p2_name="Player 2"):
    pick = prompt_choice(f"{p1_name}, pick your mark (X goes first):", ["X","O"])
    if pick == "x":
        return ("X", "O"), 0  # p1 is X, starts 
    else:
        return ("O", "X"), 1  # p2 is X, starts

def print_positions_guide():
    print("===============================HERE STARTS THE TIC-TAC-TOE GAME=====================================\n")
    time.sleep(2)
    print("These are the Tic-Tac-Toe — positions 1..9: \n")
    print(" 1 | 2 | 3 \n---+---+---\n 4 | 5 | 6 \n---+---+---\n 7 | 8 | 9 ")

def blackjack():
    user=[]
    bot=[]
    win=False
    result = True
    dealerstays=False
    print ("\n ==================================HERE STARTS THE BLACKJACK GAME===================================== \n")
    time.sleep(1)
    print("Welcome to Blackjack! You start with 2 cards, try to get as close to 21 as possible without going over. \n")
    time.sleep(4)
    # instead of simple: print ("tossing the cards...")
    print("Tossing the cards...", end="", flush=True)
    for _ in range(2):  # Repeat the animation 3 times
        for dots in ["", ".", "..", "..."]:
            print(f"\rTossing the cards{dots}   ", end="", flush=True)
            time.sleep(0.5)
    print()
    #----------------------------------------------------------------------------------
    # The game logic starts here
    #----------------------------------------------------------------------------------
    for i in range(2):
        user.append(random.randint(1,14))
        bot.append(random.randint(1,14))

    if sum(user)>=21 and sum(bot)>=21:
        print("Your total is",sum(user),"bot total is",sum(bot),"it's a tie!")
        blackjack()
    else:
        if sum(user)>=21:
            print("your total is",sum(user),"bot wins")
            result = False
        else:
            if sum(bot)>=21:
                print("bot total is",sum(bot),",you win!")
            else:
                while sum(user)<21 and win==False:
                    print()
                    print( "your cards:",user)
                    time.sleep(1)
                    print("dealer's cards:",bot)
                    another_round=input( "\nYour total is "+str(sum(user))+", while dealer's total is "+str(sum(bot))+". Do you want another card? (y/n) " )
                    print()
                    if another_round=="y":
                        user.append(random.randint(1,14))
                        print("your cards:",user)
                    if sum(bot)<sum(user) and sum(bot)<17:
                        print("dealer draws")
                        bot.append(random.randint(1,14))
                        
                    else: 
                        print("dealer stays")
                        dealerstays=True
                    if another_round=="n" and dealerstays==True:
                        if sum(user)>sum(bot):
                            print("You win! with a total of "+str(sum(user))+"!")
                            win=True
                            break
                        elif sum(user)<sum(bot):
                            print("You lose! with a total of "+str(sum(user))+"!")
                            win=True
                            result = False
                            break
                        elif sum(user)==sum(bot):
                            print("it's a tie! go again")
                            dealerstays=False
                            another_round="y"
                    if sum(user)>21:
                        print("You lose with a total of "+str(sum(user))+"!")
                        result = False
                        break
                    elif sum(bot)>21:
                        print("You win with a total of "+str(sum(user))+"!")
                        win=True
                        break
                    elif sum(user)==21:
                        print("You win with a total of "+str(sum(user))+"! ")
                        win=True
                        break
                    elif sum(bot)==21:
                        print("You lose with a total of "+str(sum(user))+"!")
                        result = False
                        break
    time.sleep(2)
    return result


def main():
    print ("\nWelcome to Tic Tac Toe! \n")
    time.sleep(1)
    print ("You can play against another human or against the computer.")
    mode = int(input("Choose mode: HUMANvsHUMAN/HUMANvsAI (please pick 1 or 2): "))
    if mode == 2:
        print ("To go first, you need to win a game of blackjack against the computer!")
        time.sleep(3)
        you_first = blackjack()
        print_positions_guide()
        if you_first:
            p1 = Human("You", "X")
            p2 = AI("O")
            start_idx = 0
        else:
            print_positions_guide()
            print ("you are O, computer is X, computer goes first")
            print ("computer is making a move...thinking hard...")
            p1 = AI("X")
            p2 = Human("You", "O")
            start_idx = 0  # X always starts; our p1 is X
    else:
        print ("Player 1 is X and Player 2 is O. Player 1 goes first.")
        time.sleep(2)
        names = [input("Enter name for Player 1: ").strip() or "Player 1",
                 input("Enter name for Player 2: ").strip() or "Player 2"]
        (m1, m2), start_idx = choose_marks(names[0], names[1])
        p1 = Human(names[0], m1)
        p2 = Human(names[1], m2)

    game = Game(p1, p2)
    # Ensure the X-player starts (Game starts with index 0)
    # If our X isn't at index 0, swap the order.
    if game.players[0].mark != "X":
        game.players[0], game.players[1] = game.players[1], game.players[0]

    game.play()

if __name__ == "__main__":
    main()

