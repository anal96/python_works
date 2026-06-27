"""
A class room attendance percentatge , a student attend 42 classes out of 50 classes.
find the attendance percentage of the student
check the student is  eligble for the minimum attendance percentage of 75% or not
"""
student_attendance=42

total_classes=50

attendance_percentage=(student_attendance/total_classes)*100

print("the attendance percentage of the student is =",attendance_percentage)

if attendance_percentage>=75:
    print("the student is eligible for the minimum attendance percentage of 75%")
else:
    print("the student is not eligible for the minimum attendance percentage of 75%")