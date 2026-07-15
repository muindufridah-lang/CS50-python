import sys
import csv
from tabulate import tabulate


if len(sys.argv)>2:
    sys.exit("Too many command-line arguments")
elif len(sys.argv)<2:
    sys.exit("Too few command-line arguments")
else:
    name=sys.argv[1]
    if name[-4:]!=".csv":
        sys.exit("Not a python file")

table=[]
with open(name) as file:
    reader=csv.reader(file)
    for line in reader:
        table.append(line)

table=list(table)
print(table)

print(tabulate(table,headers='firstrow',tablefmt='grid'))

