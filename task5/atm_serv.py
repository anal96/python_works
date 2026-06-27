# 9. ATM Balance Checker
#   Write functions for deposit, withdrawal, and balance checking in an ATM system.
def atm(n):
    bal =10000
    while True:
        
        n =input("What kind of service..(type deposit,withdrawal,balance)...")
        if n == "deposit":
            d=int(input("Enter the amount for deposit.."))
            bal += d
            print("the amount",d ,"added balance is",bal)
        elif n == "withdrawal":
            w =int(input("Enter the amount for withdrawal.."))
            bal -= w
            print("the withdraw amount is",w,"bal is ",bal)
        elif n == "balance":
            print("your balance is..,",bal)
atm(())