a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
if a > b:
    print("Greater number is:", a)
    print("Difference is:", a - b)
elif b > a:
    print("Greater number is:", b)
    print("Difference is:", b - a)
else:
    print("Both numbers are equal.")
    print("Difference is: 0")
