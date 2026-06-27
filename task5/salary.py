# 15. Employee Salary Calculator
#     Write a function to calculate employee salary including bonus and deductions.
def salary_cal():
    s=int(input("Enter the salary..."))
    b=int(input("Enter the bonus.."))
    d=int(input("Enter the deductions..."))
    bonus=(s*b)/100
    dedu=(s*d)/100
    final_sal = s+bonus -dedu
    print(final_sal)
    print("the bonus is",bonus)
    print("the deducation is",dedu)
salary_cal()