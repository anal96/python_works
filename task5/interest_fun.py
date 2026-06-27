# 6. Simple Interest Calculator
#   Create a function to calculate simple interest using principal, rate, and time

def interest(p,r,t):
    
    interest_amount=(p*r*t)/100
    total_amount = p + interest_amount
    print("interest is ",interest_amount)
    print("total amount is",total_amount)
    
    return interest_amount , total_amount
   
    
print(interest(10000,5,3))
    