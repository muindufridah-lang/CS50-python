def main():
    plates=input("Input: ")
    if is_valid(plates):
        print("Valid")
    else:
        print("Invalid")

def is_valid(s):
    return (
        test1(s)
        and test2(s)
        and test3(s)
        and test4(s)
        and test5(s)
    )


def test1(s):
    if len(s)>=2:
     return s[0].isalpha() and s[1].isalpha()
    else:
        return False

def test2(s):
     return 2<=int(len(s)) and int(len(s))<=6

def test3(s):
        return s.isalnum()


def test4(s):
    for char in s:
        if char.isdigit():
            return char!="0"
    return True


def test5(s):
    key=""
    for char in s:
        if char.isalpha():
            key+="a"
        else:
            key+=" "
    if "a a" in key or "a  a" in key:
        return False
    else:
        return True


if __name__ == "__main__":
    main()
