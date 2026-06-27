total=0

product=1

for num in range(10,26):

    if num%2==0:

        total= total+num

    else:

        product= product*num
print("the sum of even", total)
print("the product of odd", product)