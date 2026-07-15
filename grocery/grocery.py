grocery={}

while True:
    try:
        Item=input().upper()
        if not Item in grocery:
            Count=1
            grocery.update({Item:Count})
        else:
            Count=grocery[Item]
            Count+=1
            grocery.update({Item:Count})
    except EOFError:
        break

grocery=dict(sorted(grocery.items()))
count=list(grocery.values())
items=list(grocery.keys())

for i in range(len(grocery)):
    print(count[i],items[i])










