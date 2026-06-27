"""
Grocery store billing 
a customer buys 5kg rice at 60/kg 
 2kg sugar at 45/kg
 1.5liter oil at 150/liter
 a discount of 100 is appiled if the total exceeds 500
 calculatee the final bill amount

"""
rice_price=60
sugar_price=45
oil_price=150

rice_qty=5
sugar_qty=2
oil_qty=1.5

total_price=(rice_price*rice_qty)+(sugar_price*sugar_qty)+(oil_price*oil_qty)

if total_price>500:
    total_price=total_price-100
print("the final bill amount is =",total_price)