"""
E commcerce order calculation an online store  has the following 

item price= 750

qty=4
discount=10% on total price
deliver charge= 50 only if the total after discount is less than 2000 otherwise no delivery charge
find the total cost of the item
"""





item_price=750

delivery_charge=50

quantity=4

total_price=item_price*quantity

discount=(10/100)*total_price

total_cost=total_price-discount

if total_cost<2000:
    total_cost=total_cost + delivery_charge

print("the total cost of the item is =",total_cost)


