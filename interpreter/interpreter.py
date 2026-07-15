sample=input("Enter the expression you want to evaluate. ")

x=sample[:sample.find(" ")]
z=sample[sample.rfind(" "):]
y=sample.replace(x,"").replace(z,"").strip()
x=int(x)
z=int(z)

if y=="+":
    result=x+z
elif y=="-":
    result=x-z
elif y=="*":
    result=x*z
elif y=="/":
    result=x/z
else:
    result="Invalid operation"

print(f"{result:.1f}")






