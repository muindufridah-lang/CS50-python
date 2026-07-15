
answer=input("What is the answer to the Great Question of Life,the Universe, and Everything? ")
answer=answer.title().strip().replace("-"," ")
if answer=="42" or answer=="Forty two":
        print("Yes")
else:
        print("No")


