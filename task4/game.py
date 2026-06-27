#.11. Guess the Number Game
    # System sets a number (e.g., 7). User keeps guessing until correct. Show number of attempts
n=0
num= 7
count =0

while (n!=num):
    n=int(input("guess the number..."))
    count+=1
print("guess number is crt , attempt is..",count)
    