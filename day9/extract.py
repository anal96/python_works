"""
extract  a number
"""

number=int(input("Enter a number..:"))
sum =0
while(number!=0):#number is not equal to zero

    last_digit = number%10#extract the last digit of the number
    print(last_digit)#print the last digit
    number=number//10#remove the last digit from the number
    sum += last_digit
print("the sum of the digits is..",sum)