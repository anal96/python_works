"""
find last digit ,squre and sum of the digit

"""

number=int(input("Enter a number..:"))

sum =0
product=1

while(number!=0):

    last_digit = number%10
    print(last_digit)
    number=number//10
    product = last_digit**2
    sum += product
print("the square sum of the given number is...,",sum)