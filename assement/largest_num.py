"""
display largest number
"""

number =int(input("Enter a number..:"))
largest = 0
while(number!=0):
    digit = number%10
    if digit>largest:
        largest = digit
    number= number//10
print("the largest digit is..",largest)

