#check if a number is divisible by 3 and 5
n=int(input())
if(n%3==0) and (n%5==0):
    print("divisible by 3 and 5".format(n))
else:
     print("not divisible by 3 and 5".format(n))
