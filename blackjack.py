import random 
import time
def blackjack():
    user=[]
    bot=[]
    win=False
    result = True
    dealerstays=False
    print ("\n ==================================THE BLACKJACK GAME STARTS HERE===================================== \n")
    time.sleep(1)
    print("Welcome to Blackjack! You start with 2 cards, try to get as close to 21 as possible without going over. \n")
    time.sleep(2)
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

    if sum(user)>=21 and sum(user)>=21:
        print("your total is",sum(user),"bot total is",sum(bot),"it's a tie! reload the game to go again")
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


blackjack()