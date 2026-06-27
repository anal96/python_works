import random

db_n = random.randint(1,10)
attempt_count =0 
while (True):

    if attempt_count == 5:
        print("you have used all attempts...you lose")
        break
    attempt_count += 1
    n =int(input("guess the number..."))

    if n==db_n:
        print("guess number is crt...you win")

        break
    print("try again")

