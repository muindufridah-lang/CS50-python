import pyfiglet
import sys

if len(sys.argv)==1:
    text=input("Input: ")
    f=pyfiglet.figlet_format(text)

elif len(sys.argv)==3:
    list=list(pyfiglet.FigletFont.getFonts())
    if sys.argv[2] in list:
        if sys.argv[1]=="-f" or sys.argv[1]=="--font":
            text=input("Input: ")
            f=pyfiglet.figlet_format(text,font=sys.argv[2])

        else:
            sys.exit("Invalid arguments")
    else:
        sys.exit("Invalid font")
else:
    sys.exit("Too many arguments")
print(f)





