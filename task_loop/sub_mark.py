# 5. Write a program to check exam result: If any subject mark < 40 → Fail If all ≥ 40 and average ≥ 75 → Distinction If average ≥ 60 → First Class Else → Pass

sub1=int(input("Enter the mark of sub1...:"))
sub2=int(input("Enter the mark of sub2...:"))
sub3=int(input("Enter the mark of sub3...:"))

if sub1<40 or sub2 <40 or sub3 <40:
    
    print("fail")
else:
    average=(sub1+sub2+sub3)/3
    
if average >=75:
        print("Distinction")
   
elif average >=60:
    
     print("First class")
else:
    print("Pass")