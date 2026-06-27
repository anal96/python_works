start =int( input("Enter the start limit...:"))

stop = int(input("Enter the stop limit...:"))

total = 0

for num in range(start,stop+1):#1, stop+1 because the range function excludes the last number

    total = total+num

print("The total is...:",total)