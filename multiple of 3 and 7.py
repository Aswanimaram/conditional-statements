#check whether a number is a multiple of 3 and 7
n=int(input())
if n%3 is 0:
    print("n is a multiple os 3")
    if n%7 is 0:
        print("n is a multiple os 7")
    else:
        print("n is a multiple of 3,but not a multiple of 7")
