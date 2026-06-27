"""
checkt the number is +ve ,-ve or zero,invalid

"""
number=int(input("Enter a number...:"))

if number>0:
    print("Number is postive")

elif number<0:
    print("Number is negative")

elif number ==0:
    print("Number is zero")
    
else:
    print("Invalid input")