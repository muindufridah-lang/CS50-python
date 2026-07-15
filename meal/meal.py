def main():
    time=input("What time is it? (For 12 hour system, add 'am' or 'pm')")

    time=convert(time)

    if 7.0<=time and time<=8.0:
        print("Breakfast time")
    elif 12.0<=time and time<=13.0:
        print("Lunch time")
    elif 18.0<=time and time<=19.0:
        print("Dinner time")
    else:
        return 20

def convert(x):
   if "am" in x or "12" in x:
    x=x.replace("am","").replace("pm","")
    hours , minutes=x.split(":")
    x=int(hours)+int(minutes)/60
    return float(x)

   elif "pm" in x:
    x=x.replace("pm","")
    hours , minutes=x.split(":")
    x=(int(hours)+12)+int(minutes)/60
    return float(x)

   else:
    hours , minutes=x.split(":")
    x=int(hours)+int(minutes)/60
    return float(x)

main()

