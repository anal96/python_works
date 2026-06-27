# 3. Write a program to calculate discount: Purchase amount: <1000 → 5% 1000–5000 → 10% >5000 → 15%

purchase_amount=int(input("Enter the purchase amount..:")) 
if purchase_amount<=1000: 
    discount=(5/100)*purchase_amount 
elif purchase_amount in range(1000,5001):
    discount=(10/100)*purchase_amount 
elif purchase_amount>=5000: 
    discount=(15/100)*purchase_amount 
else: 
    print("No discount") 
    
total_amount = purchase_amount -  discount
   
print("the total discount is",discount)    
print("the total amount after discount is",total_amount)
