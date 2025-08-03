#check whether a given number is positive,negative or zero and even or odd
num=int(input())
if(num==0):
    print("Zero")
elif(num>0):
    print("positive")
else: 
    print("negative")
if(num%2==0):
    print("Even")
else:
    print("Odd")
