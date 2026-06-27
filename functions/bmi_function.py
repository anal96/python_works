def bmi_calulator(height_in_cm,weight_in_kg):

    height_in_metre = height_in_cm/100

    bmi = weight_in_kg/height_in_metre**2

    return bmi

print(bmi_calulator(170,70))