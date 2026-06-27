# 8. ATM Withdrawal System
#   User has a balance of 10000. Allow withdrawals until balance becomes zero or user exits. Display remaining balance after each transaction.



atm=10000

while( atm > 0):
    user=(input("Enter the amount (or type exit).."))
    if user =="exit":
        print("Thankyou")
        break
    user =int(user)
    
    if user>atm:
        print("infussicent balance")
    else:
        atm -= user
        print("the reaming balance",atm)
    if atm ==0 :
        print("Atm balance is zero")