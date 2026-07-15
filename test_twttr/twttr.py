import sys
def main():
    try:
        word=input("Input: ")
        print(shorten(word))

    except ValueError:
        sys.exit(1)

def shorten(word):
        vowels=["a","i","o","u","e"]
        for char in word:
            for i in vowels:
                if char.lower()==i:
                    word=word.replace(char,"")
                else:
                    word=word
        return word

if __name__ == "__main__":
    main()
