"""
11. Ask the user to enter a year.
    Display "Leap year" if divisible by 4, otherwise "Not a leap year".

"""
year=int(input("Enter a year..:"))

if (year%100==0 and year%400==0) or (year%100!=0 and year%4==0):
    #checking for the centry year and its is an leap yr  #checking for non centry year and its is an leap yr    
    print("Leap year")
    
else:
    print("Not a leap year")

#if centry year is divisible by 100 then it must be divisible by 400 to be a leap year
#if non centry year is divisible by 4 then it is a leap year
