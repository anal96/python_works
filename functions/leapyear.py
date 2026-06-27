def leap_year(year):
    if year%100==0 and year%400==0 or year%100!=0 and year%4==0:
        return True
    else:
        return False
    
# input_year=int(input("Enter a year..:")) 
print(leap_year(2020))#input_year))
print(leap_year(2021))
print(leap_year(2024))