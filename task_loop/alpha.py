# Write a program to check character type: Alphabet → check uppercase or lowercase Digit → print "Number" Special character → print "Special Character"
char=input("Enter a character..:")

if char.isalpha():
    if char.isupper():
        print("Upper case")
    else:
        print("Lower case")

elif char.isdigit():
    print("Number")
else:
    print("Special character")