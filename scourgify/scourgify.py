import sys
import csv


if len(sys.argv)>3:
    sys.exit("Too many command-line arguments")
elif len(sys.argv)<3:
    sys.exit("Too few command-line arguments")
else:
    before=sys.argv[1]
    if before[-4:]!=".csv":
        sys.exit("Not a CSV file")

joint=[]
with open(before) as file:
    reader=csv.reader(file)
    for line in reader:
        joint.append(line)

names=[]
for line in joint[1:]:
    last,first=line[0].split(",")
    entry=[first.strip(),last.strip(),line[1].strip()]
    names.append(entry)


with open(sys.argv[2], 'w') as file:
    writer=csv.writer(file)
    writer.writerow(["first", "last", "house"])
    for line in names:
        writer.writerow(line)



