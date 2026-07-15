def main():
   while True:
      try:
        frac=input("Fraction: ")
        out=convert(frac)
        level=gauge(out)
        print(level)
      except ValueError:
         continue
      except ZeroDivisionError:
         continue
      break


def convert(fraction):
    x , y= fraction.split("/")
    x=int(x)
    y=int(y)
    if x>y:
     raise ValueError
    elif y<0 or x<0:
     raise ValueError
    else:
        fraction=(x)/(y)
        return round(fraction*100)

def gauge(percentage):
    if percentage<=1:
        return "E"
    elif percentage<99:
        return f"{percentage}%"
    else:
        return "F"


if __name__ == "__main__":
    main()
