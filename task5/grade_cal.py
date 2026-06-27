# 8. Student Grade Calculator
#   Create a function that accepts marks and returns grade based on conditions.
def grade_cal(sub):
        if sub <40:
            return "F"
        elif sub <50:
            return "C"
        elif sub <60:
            return "B"
        elif sub <80:
            return "A"
        else:
            return "A+"

print(grade_cal(40))