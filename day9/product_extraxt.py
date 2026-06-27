number=int(input("Enter a number..:"))

product =1

while(number!=0):

    last_digit= number%10

    print(last_digit)

    number= number//10

    product *= last_digit
print("the product of the digits is..",product)