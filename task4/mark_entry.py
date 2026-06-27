# 9. Student Marks Entry
#   Keep asking marks for students. Stop when user enters -1. Display total students and average marks.
total_students=0
total=0
mark=0
while (mark!=-1):
    
     mark=int(input("Enter marks of student or (-1 to stop) "))
     
     if mark!=-1:
         total += mark
         total_students +=1
        
if total_students > 0:
    avg = total / total_students
    print("Total students:", total_students)
    print("Average marks:", avg)

else:
    print("No marks entered.")