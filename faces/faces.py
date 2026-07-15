def convert(text):
    return text.replace(":(","🙁").replace(":)","🙂")


def main():
    phrase=input("What would you like to share? ")
    print(convert(phrase))

main()
