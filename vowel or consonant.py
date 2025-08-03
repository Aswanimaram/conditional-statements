#given character is vowel or a consonant
char=input()
if char.isalpha():
    if char.lower() in 'aeiou':
        print("Vowel")
    else:
        print("Consonant")
else:
    print("Not an alphabet")
