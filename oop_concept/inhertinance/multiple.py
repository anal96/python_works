class Mother:# this is multiple level which has the child inhert the two parent
    def dance(self):
        print("mother has dancing skill")

class Father:
    def coding(self):
        print("father has coding skill")

class Child(Mother,Father):
    def sleeping(self):
        print("Sleeping skill")

Child_instance=Child()
Child_instance.coding()
Child_instance.dance()
Child_instance.sleeping()