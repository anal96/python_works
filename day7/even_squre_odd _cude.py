"""
sum of even squares and odd cubes from 10 to 20
"""
sum_of_even =0
sum_of_odd= 0


for num in range(10,21):

    if num%2==0:
        sum_of_even = sum_of_even + num**2
    else:
        sum_of_odd = sum_of_odd + num**3

print("the sum of even squares is",sum_of_even)
print("the sum of odd cubes is",sum_of_odd)