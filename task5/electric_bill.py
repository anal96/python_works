# 10. Electricity Bill Calculator
#     Create a function to calculate electricity bill using slab system.


def elec_bill(n):
    total =0
    n=int(input("Enter the unit consumed..."))
    if n<=100:
        total = n*4
        print("the total is",total)
    elif n<=200:
        total = (100*4) + (n -100)*6
        print("total is",total)
    elif n>200:
        total =(100*4)+(100*6)+(n-200)*8
        print("total is",total)
        
elec_bill(())