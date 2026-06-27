start = int(input("Enter the starting number: "))
stop = int(input("Enter the stopping number: "))

product =1

for num in range(start,stop+1):#1, stop+1 because the range function excludes the last number

    product = product*num

print("The product is...:",product)