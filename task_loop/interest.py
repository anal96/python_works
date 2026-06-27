# 10. Write a program to calculate bank interest: Age < 18 → 4% 18–60 → 6% >60 → 8%

age=int(input("Enter the age...:"))

if age<18:
    print("the interest rate = 4%")
elif age >=60:
    print("the interest rate = 8%")
else:
    print("the interest rate =6%")
    