# 1. Write a program to calculate salary with bonus: If salary < 20000 → 20% bonus 20000–50000 → 10% bonus >50000 → 5% bonus

salary=int(input("Enter the salary...:"))

if salary <=20000:
    bonus=(20/100)*salary
elif salary in range(20000,50000):
    bonus=(10/100)*salary
elif salary >=50000:
    bonus=(5/100)*salary

final_salary = bonus + salary

print("Your final salary after bonus is",final_salary)
print("bonus is",bonus)