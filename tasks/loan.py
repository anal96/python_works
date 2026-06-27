
# Q11
#  Loan Calculation (Basic EMI Approximation)*
# Loan amount = ₹50,000
# Interest rate = 10% per year
# Time = 2 years

# Task:

# * Calculate total interest
# * Calculate total amount to be paid
# * Calculate approximate monthly payment


loan_amount = 50000

interest_rate = 10

time_years = 2

total_interest = (loan_amount * interest_rate * time_years) / 100

total_amount = loan_amount + total_interest

approx_monthly_payment = total_amount / (time_years * 12)

print("Total interest:", total_interest)
print("Total amount to be paid:", total_amount)
print("Approximate monthly payment:", approx_monthly_payment)
