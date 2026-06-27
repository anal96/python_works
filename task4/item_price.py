# 10. Shopping Cart Total
#     User enters item prices continuously. Stop when user types "done". Calculate total bill.
total_bill =0
item_count =0 

while True:
    item_price=input("Enter the item price or(type done)...")
    
    if item_price =="done":
        print("Thankyou")
        break
    
    item_price = int(item_price)
    
    total_bill += item_price
    item_count +=1
    
if item_count >0:
    print("the total bil is ",total_bill)
    print("There are ",item_count,"items")
    
else:
    print("no items")
    
    