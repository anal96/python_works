# Q8
# *8. Electricity Bill Calculation*
# Electricity usage:

# * First 100 units → ₹5/unit
# * Next 100 units → ₹7/unit
# * Remaining units → ₹10/unit

# User consumed 250 units.

# Task: Calculate total bill.

units_consumed = 250

if units_consumed <= 100:
    total_bill = units_consumed * 5
elif units_consumed <= 200:
    total_bill = (100 * 5) + ((units_consumed - 100) * 7)
else:
    total_bill = (100 * 5) + (100 * 7) + ((units_consumed - 200) * 10)

print("Total bill:", total_bill)