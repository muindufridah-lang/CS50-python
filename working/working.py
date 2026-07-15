import re
import sys


def main():
    print(convert(input("Hours: ")))



def convert(s):
    time=re.search(r"^((0?[1-9]|1[0-2])(:[0-5][0-9])? (AM|PM)) to ((0?[1-9]|1[0-2])(:[0-5][0-9])? (AM|PM))$",s)
    if time:
        start=time.group(1)
        if ("AM" in start and not "12" in start) or ("12" in start and "PM" in start):
            start=start.strip("AMPM")
            if ":" in start:
                hours,minutes=start.split(":")
                hours=f"{int(hours):02}"
                start=f"{hours}:{minutes.strip()}"
            else:
                start=f"{int(start):02}:00"

        elif "AM" in start and "12" in start:
            start="00:00"

        elif "PM" in start:
            start=start.strip("PM")
            if ":" in start:
                hours,minutes=start.split(":")
                hours=int(hours)
                hours+=12
                start=f"{hours}:{minutes.strip()}"
            else:
                start=int(start)+12
                start=f"{start}:00"

        end=time.group(5)
        if ("AM" in end and not "12" in end) or ("12" in end and "PM" in end):
            end=end.strip("AMPM")
            if ":" in end:
                hours,minutes=end.split(":")
                hours=f"{int(hours):02}"
                end=f"{hours}:{minutes.strip()}"
            else:
                end=f"{int(end):02}:00"

        elif "AM" in end and "12" in end:
            end="00:00"

        elif "PM" in end:
            end=end.strip("PM")
            if ":" in end:
                hours,minutes=end.split(":")
                hours=int(hours)
                hours+=12
                end=f"{hours}:{minutes.strip()}"
            else:
                end=int(end)+12
                end=f"{end}:00"

        return (f"{start} to {end}")
    else:
        raise ValueError


if __name__ == "__main__":
    main()
