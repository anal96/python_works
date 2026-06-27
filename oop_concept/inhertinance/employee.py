class Employee:
    def __init__(self,name,id,dept,):
        self.name=name
        self.id=id
        self.dept=dept

    def display_employee(self):
        print(self.name,self.id,self.dept)

class Developer(Employee):
    def __init__(self, name, id, dept,lang,framework):
        super().__init__(name, id, dept)
        self.lang=lang
        self.framework=framework
    def display_developer(self):
        print(self.lang,self.framework)


Developer_instance=Developer("anal",123,"it","python","django")
Developer_instance.display_employee()
Developer_instance.display_developer()

        
        