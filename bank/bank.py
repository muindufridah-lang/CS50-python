greet=input("What would you like to say? ")
greet=greet.strip().capitalize()
if greet[:5]=="Hello":
    print("$0")
elif greet[0]=="H":
    print("$20")
else:
    print("$100")

