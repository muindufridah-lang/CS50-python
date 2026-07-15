import random

#prompt for a level(n)(convert to an integer)
#check if its a positive integer and prompt again if its not
while True:
    try:
        level=int(input("level: "))
        if level<0:
            raise ValueError
        else:
            break
    except ValueError:
        continue

#using random module, generate a number between 1 and n, inclusive of n
answer=random.randint(1,level)

#prompt for an input guess
#check if its a positive integer and prompt again if its not
while True:
    try:
        guess=int(input("Guess: "))
        if guess<=0:
            raise ValueError
        elif guess<answer:
            print("Too small!")
            raise ValueError
        elif guess>answer:
            print("Too large!")
            raise ValueError
        else:
            print("Just right!")
            break
    except ValueError:
        continue

