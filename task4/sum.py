# 3. Sum Until Zero
#   Ask the user to enter numbers continuously. Stop when they enter 0 and print the total sum
    
    
num =int(input("Enter a number continously..."))
total = 0
while(num!=0):
    num =int(input("Enter a number continously..."))
    total += num
print("the total is",total)
    
