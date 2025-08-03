a = float(input("Enter first side: "))
b = float(input("Enter second side: "))
c = float(input("Enter third side: "))
sides = sorted([a, b, c])
if sides[0]**2 + sides[1]**2 == sides[2]**2:
    print("The given sides form a right-angled triangle.")
else:
    print("The given sides do NOT form a right-angled triangle.")
