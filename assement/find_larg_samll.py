number =int(input("Enter a number..:"))

largest =0
smallest =number%10

while (number!=0):

    digit = number%10

    if digit>largest:
        largest = digit
        
    if digit<smallest:
        smallest = digit
    number = number//10
print("the largest digit is..",largest)
print("the smallest digit is..",smallest)