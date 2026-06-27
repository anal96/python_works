class Employee:
    def __init__(self,name,id,salary):
        self.name=name
        self.id=id
        self.salary=salary


        
class Manager(Employee):
    def __init__(self, name, id, salary,dept,designation):
        super().__init__(name, id, salary)
        self.desgination= designation
        self.dept=dept

        

    def annual_salary(self):
        print("Annual salary",self.salary*12)
        

manager_instance=Manager("anal",1234,52000,"it","hr")

manager_instance.annual_salary()


