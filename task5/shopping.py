# 12. Shopping Cart Total
#     Create a function that accepts item prices and returns total bill amount.

def shopping(n):
    total =0
    while True:
        n=int(input("Enter the item price..(to stop type 0...)"))
        total +=n
        if n==0:
            break
    return total
    
print(shopping(()))