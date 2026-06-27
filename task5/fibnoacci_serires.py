# 14. Fibonacci Series Function
#     Create a function to generate Fibonacci series up to n terms.
# 0 1 1 2 3 5 8 13
def fibonacci(n):
    a=0
    b=1
    count =0
    while count < n:
        print(a)
        c=a+b
        a=b
        b=c
        count +=1
        
    
fibonacci(5)  