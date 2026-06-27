### inhertinace is the child class accqurie the property and methods of the parent class

class parent:
    def car(self):
        print("dezire")

class child(parent):#the child class inhert the parent class
    def scooty(self):
        print("Dio")


child_instance=child()
child_instance.scooty()
child_instance.car()#can acces the parent class method