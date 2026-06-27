# 6. odd Numbers Counter
#   Ask the user for a number and count how many odd numbers exist from 1 to that number.

number=int(input("Enter a number...:"))

count =0 

num=1

while(num<=number):
    if num%2!=0:
        count+=1
    num+=1
print(count)