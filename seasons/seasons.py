from datetime import date,datetime
from num2words import num2words
import sys
def main():
    try:
        string=input("Date of Birth: ")
        birth_date=datetime.strptime(string,"%Y-%m-%d").date()

    except ValueError:
        sys.exit("Invalid date")
    age=num2words(calculate(birth_date)).replace(" and "," ").capitalize()
    print(f"{age} minutes")

def calculate(x):
    return (date.today() - x).days * 24 * 60

if __name__ == "__main__":
    main()

