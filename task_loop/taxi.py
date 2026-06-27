# 6. Write a program to calculate taxi fare: First 5 km → Rs.10/km Next 5 km → Rs.8/km Remaining → Rs.5/km

km =int(input("Enter travlled km..:"))
fare=0

if km <=5:
   fare = km*10
elif km <=10:
    fare = (5*10) +(km - 5)*8
else:
    fare = (5*10) + (5*8)+ (km - 10)*5 
    
print("You fare is..:",fare)