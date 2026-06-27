"""
an anoyums function with single expression
"""


#in normal way 
def add (n1,n2):
    return n1+n2#only single expression

print(add(10,20))




#in one single line works when using only single expression
add=lambda n1,n2:n1+n2
print(add(10,20))


sub=lambda n1,n2:n1-n2
print(sub(20,12))


odd_or_even=lambda num:"even" if num%2==0 else "odd"

print(odd_or_even(10))



cube=lambda num:num**3
print(cube(3))


sq=lambda num:num**2
print(sq(3))


largest=lambda a,b:a if a>b else b
print(largest(50,20))


smallest=lambda a,b :min(a,b)  
print(smallest(20,50))
