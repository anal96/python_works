limit= int(input("Enter the limit..:"))

odd_count= 0
even_count = 0 

for num in range(1,limit+1):
    if num%2==0:

        even_count +=1
    else:
        odd_count +=1
print(f"the even counts..{even_count})")
print(f"the odd counts..{odd_count})")
