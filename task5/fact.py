# 13. Factorial Calculator
#     Ask the user for a number and calculate its factorial using a while loop

fact=1
n=int(input("Enter a number..."))
num=1
while num<=n:
    fact=fact*num
    num+=1
print(fact)