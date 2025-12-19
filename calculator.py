def add(a,b):
    return a + b
def subtract(a,b):
    return a - b

print("simple calculator")
print("1.add")
print("2.subtract")

choice = input("enter choice (1/2): ")
num1 = float(input("enter first num: "))
num2 = float(input("enter second num: "))

if choice == "1":
    print("result:",add(num1,num2))
elif choice =="2":
    print("result:",subtract(num1,num2))
else:
    print ("invalid choice")