#check whether a character is uppercase,lowercase,digit or special symble
ch=input()
if ch.isdigit():
    print(f"{ch} is a digit")
elif ch.islower():
    print(f"{ch} is a lowercase character")
elif ch.isupper():
    print(f"{ch} is a uppercase character")
else:
    print(f"{ch} is a special character")
