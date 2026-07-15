while True:
    try:

        frac=input("Fraction: ")
        x , y= frac.split("/")
        x=int(x)
        y=int(y)
        frac1=(x)/(y)

        if x>y:
            raise ValueError
        if y<0 or x<0:
            raise ValueError

    except ValueError:
        continue
    except ZeroDivisionError:
        continue
    break

out=round(frac1*100)

if out<=1:
    print("E")
elif out<99:
    print(f"{out}%")
else:
     print("F")
