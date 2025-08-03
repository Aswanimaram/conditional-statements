#Assign greads based on marks
marks=int(input())
if marks>=90 and marks<=100:
    print("grade:+A")
elif marks>=80:
    print("grade:A")
elif marks>=70:
    print("grade:B")
elif marks>=60:
    print("grade:c")
elif marks>=50:
    print("grade:D")
elif marks>=40:
    print("grade:E")
else:
    print("Fail")
