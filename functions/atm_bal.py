balance =10000

while True:

    amount = int(input("Enter the amount for the withdrwal"))

    if amount > balance:
        print("Insufficient balance")

        break

    balance = balance - amount

    print("Remaining balance is ",balance)