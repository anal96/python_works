# 7. Write a program to check BMI category: <18.5 → Underweight 18.5–24.9 → Normal 25–29.9 → Overweight ≥30 → Obese
height_in_cm =int(input("Enter the height...:"))
weight_in_kg=int(input("Enter the wieght...:"))

height_in_metre = height_in_cm/100

bmi = weight_in_kg/(height_in_metre**2)

bmi =round(bmi,2)

if bmi<18.5:
    print("Underweight bmi is",bmi)
elif bmi <24.9:
    print("Normal bmi is",bmi)
    
elif bmi <29.9:
    print("Over weight bmi is",bmi)
    
elif bmi >=30:
    print("Obese bmi is",bmi)