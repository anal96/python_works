# 7. Multiplication Table Function
#   Write a function that prints the multiplication table of a given number.

def multplication(n):
    for i in range(1,11):
        multi=n*i
        print(i,"x",n ,"=",multi)
    
        
multplication(5)