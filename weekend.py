day = int(input("Enter day number (1-7): "))
if 1 <= day <= 5:
    print("It's a Weekday.")
elif day == 6 or day == 7:
    print("It's a Weekend.")
else:
    print("Invalid day number! Please enter a number between 1 and 7.")
