names=[]
while True:
    try:
        names.append(input("Name: "))
    except EOFError:
        print()
        break

statements=""
name=names[:-1]
if len(names)==2:
    statements=statements + names[0] + " and " + names[1]
elif len(names)>2:
    for i in name:
        statements= statements + i + ", "
    statements=statements + "and " +names[-1]
else:
    statements=names[0]

print(f"Adieu, adieu, to {statements}")


