class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    
class Teacher(Person):
    def __init__(self, name, age,sub,sal):
        super().__init__(name, age)
        self.sub=sub
        self.sal=sal

    def annual_sal(self):
        print("Annual sal is",self.sal*12)

teacher_instacne=Teacher("fayiz",35,"phyics",25000)
teacher_instacne.annual_sal()