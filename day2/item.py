"""
item price =950

qunatity =5
 
discount =8% on total price

deliver charge = 47
find the total cost of the item
"""

item_price=950

quantity=5

total_price=item_price*quantity

discount=(8/100)*total_price

deliver_charge=47

total_cost=total_price - discount + deliver_charge
print("the total cost of the item is =",total_cost)