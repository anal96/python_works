# Q2

# *2. Salary Breakdown*
# An employee has:

# * Basic salary = ₹25,000
# * HRA = 20% of basic
# * Bonus = ₹5,000
# * Tax = 10% on total salary (basic + HRA + bonus)

# Task: Find the final in-hand salary

basic_salary = 25000

hra =20 / 100 * basic_salary

bonus = 5000

tax = 10 / 100 * (basic_salary + hra + bonus)

final_salary = (basic_salary + hra + bonus) - tax
print("Final in-hand salary:", final_salary)