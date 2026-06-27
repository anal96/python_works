class Parent:#method overriding
    def car(self):#alredy defined in parent class
        print("dezire")

    def bike(self):
        print("dio")

class Child(Parent):# again re define in the child class the same method of the parent class 
    def car(self):
        print("fortuner")#so the python will print this

    def bike(self):
        print("bullet")

child_instance=Child()
child_instance.bike()
child_instance.car()