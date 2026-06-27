number=[1,2,3,4,5,6,7,8,9,10]

even=[]

odd=[]

for num in number:
    if num%2!=0:
        odd.append(num)
    else:
        even.append(num)
print(odd)
print(even)