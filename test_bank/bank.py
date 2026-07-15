def main():
    greeting=input("What would you like to say? ")
    print(f"${value(greeting)}")


def value(greeting):
    greet=greeting.strip().capitalize()
    if greet[:5]=="Hello":
        return 0
    elif greet[0]=="H":
        return 20
    else:
        return 100


if __name__ == "__main__":
    main()
