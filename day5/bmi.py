height_in_cm =int (input("Enter the height..:"))

weight_in_kg =int(input("Enter the weight...:"))

height_in_metre = height_in_cm/100

bmi = weight_in_kg/(height_in_metre**2)

bmi= round(bmi)
#round for roundig the values and ,2 for the deciml points after that

# print(bmi)
if bmi <19:

    print("Underweight")

elif bmi in range(19,25):

    print("Normal weight")

elif bmi in range(25,30):

    print("Overweight")

else:
    print("Obese")

