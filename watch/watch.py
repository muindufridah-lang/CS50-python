import re
import sys


def main():
    print(parse(input("HTML: ")))


def parse(s):
    match=re.search(r'.+src="(https?://)(www\.)?((youtu)(be)\.com/embed(/xvFZjo5PgG0))".+',s)
    if match:
        match=match.group(3)
        url=re.search(r"(youtu)(be)\.com/embed(/xvFZjo5PgG0)",match)
        url="https://"+url.group(1)+"."+url.group(2)+url.group(3)
        return url

if __name__ == "__main__":
    main()
