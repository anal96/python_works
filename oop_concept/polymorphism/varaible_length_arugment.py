def add(*args):# ""*"varablename" will accept any number of parametes as tuple 
    print(args)#(10),(10,20),('10,20,30)

add(10)
add(10,20)
add(10,20,30)#this will accept as tuple due to the donot change/update the content 
"""
* this accpet as tuple
** this will accept as the dicitonary
"""
def display_Student(**kwargs):#accept any noof parametres in dictinary
    print(kwargs["course"])

display_Student(roll=1234,name="anal",course="datascince")