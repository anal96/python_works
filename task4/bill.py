# 15. Electricity Bill Calculator
#     Ask user for units consumed. Calculate bill until user enters 0. Apply simple slab rates (you can define logic).

# per unit 5/-

unit =5
total =0

num=1
while num!=0:
    num=int(input("Enter the unit consumed...(or to stop 0)"))
    total= total + num*unit
print("total bill is ",total)