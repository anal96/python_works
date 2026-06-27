# 11. Write a program for movie ticket pricing: Age < 12 → Rs.100 12–60 → Rs.200 >60 → Rs.150 Weekend → add Rs.50 extra
age=int(input("Enter the age...:"))
day =input("is it weekend ? (yes/no)")

if age<12:
    price = 100
elif age<=60:
    price = 200
else:
    price = 150
    
if day.lower() == "yes":
    price +=50
print("Your ticket price is ",price)