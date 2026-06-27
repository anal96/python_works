# 14. Fibonacci Series
#     Print Fibonacci series up to n terms using a while loop.


n=int(input("Enter a number.."))

a=0
b=1

count =0

while count<n:
    print(a)
    
    c=a+b
    a=b
    b=c
    count+=1

    