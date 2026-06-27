"""
15. Ask the user to enter total shopping items count.
    If items are more than 10, display "Bulk order", else "Normal order".
"""


item_count=int (input("Enter shopping item count"))
if item_count>=10:
    print("Bulk order")
else:
    print("Normal order")