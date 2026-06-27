# . Write a program to check shopping delivery: Order amount > 2000 → Free delivery 1000–2000 → Rs.50 delivery <1000 → Rs.100 delivery
order_amount = int(input("Enter the order amount..:"))

if order_amount>2000:
    print("Free delivery")
elif order_amount in range(1000,2001):
    print("Rs 50/- delivery charge")
elif order_amount<1000:
    print("Rs100/- delivery charge")