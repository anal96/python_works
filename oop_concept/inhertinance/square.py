class Shape:
    def __init__(self,name):
        self.name=name

class Square(Shape):
    def __init__(self, name,edge):
        super().__init__(name)
        self.edge=edge

    def display_squre(self):
        print(self.name,self.edge)

square_instnace=Square("squre",4)
square_instnace.display_squre()