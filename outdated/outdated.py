months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
]


def formatA(x):
    month, date, year = x.split("/")
    month = int(month)
    date = int(date)
    year = int(year)
    if month <= 12 and date <= 31:
        print(f"{year}-{month:02d}-{date:02d}")
        return
    else:
        raise ValueError


def formatB(x):
    month, date, year = x.split(" ")
    month = month.title()
    month = months.index(month) + 1
    month = int(month)
    date = date.rstrip(",")
    date = int(date)
    year = int(year)
    if month <= 12 and date <= 31:
        print(f"{year}-{month:02d}-{date:02d}")
        return
    else:
        raise ValueError


def main():
    while True:
        try:
            entry = input("Date: ")
            if "/" in entry:
                formatA(entry)
            elif "," in entry:
                formatB(entry)
            else:
                raise ValueError
            break
        except ValueError:
            continue


main()
