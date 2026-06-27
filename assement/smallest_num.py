"""
display smallest number
"""

number=int(input("Enter a number..:"))


smallest = number%10


while(number!=0):

    digit = number%10

    if digit<smallest:

        smallest = digit

    number=number//10
print(f"the smallest digit is ..{smallest})")