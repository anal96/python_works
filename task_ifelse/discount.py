"""
9. Ask the user to enter bill amount.
   If amount is 1000 or more, display "Discount applied", else "No discount".
"""


bill_amount = int(input("Enter the bill amount...:"))
if bill_amount >=1000:
    print("Discount applied")
else:
    print("No discount")