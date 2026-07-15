import random


def main():
    level = get_level()
    questions = 0
    score = 0
    n=0
    values=generate_integer(level)
    while questions < 10:
        x=values[n]
        y=values[n+1]
        n=n+2
        score = prompt(x, y, score)
        questions += 1


    print(f"Your score is {score}")


def get_level():
    while True:
        try:
            level = int(input("Level: "))
            if level > 3 or level < 1:
                raise ValueError
            else:
                return level
                break
        except ValueError:
            continue


def generate_integer(level):
    values=[]
    for i in range(20):
        if level == 1:
            x = random.randint(0, 9)
        elif level == 2:
            x = random.randint(10, 99)
        else:
            x = random.randint(100, 999)
        values.append(x)
    return values


def prompt(x, y, score):
    incorrect=0
    while incorrect<3:
        try:
            attempt = int(input(f"{x} + {y} = "))
        except ValueError:
            print("EEE")
            incorrect+=1
            continue

        if attempt==(x+y):
            break
        else:
            print("EEE")
            incorrect+=1
            continue
    if incorrect!=3:
        score+=1
        return score
    else:
        print(f"{x} + {y} = {x+y}")
        return score





if __name__ == "__main__":
    main()
