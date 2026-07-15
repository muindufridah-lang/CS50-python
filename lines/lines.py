import sys
import csv


if len(sys.argv)>2:
    sys.exit("Too many command-line arguments")
elif len(sys.argv)<2:
    sys.exit("Too few command-line arguments")
else:
    name=sys.argv[1]
    if name[-3:]!=".py":
        sys.exit("Not a python file")


content=[]
with open(name) as file:
    for line in file:
        line=line.rstrip().replace(" ","")
        if line=="":
            continue
        elif line[0]=="#":
            continue
        else:
            content.append(line)

print(len(content))
