num1=int(input("Enter first number..:"))
num2=int(input("Enter second number..:"))
num3=int(input("Enter third number..:"))

smallest_num = min(num1,num2,num3)#minimum of three numbers

gcd =1
for i in range(1,smallest_num+1):

    if num1%i==0 and num2%i==0 and num3%i==0:
        gcd =i
print("the gcd is..",gcd)
