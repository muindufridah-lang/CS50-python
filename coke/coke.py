cost=50
while cost>0:
    paidamt=int(input("Insert coin: "))
    if paidamt==25 or paidamt==10 or paidamt==5:
        cost=cost-paidamt
        if cost>0:
            print(f"Amount Due: {cost}")
        else:
            change=cost-(cost*2)
            print("Change Owed: "+ str(change))
    else:
        print(f"Amount Due: {cost}")

