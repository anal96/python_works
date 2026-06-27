class Employee:

    def set_att(self,name,desig,salary,gender):
        self.name=name
        self.designation=desig
        self.salary=salary
        self.gender=gender

    def display_att(self):
        print(self.name,self.designation,self.salary,self.gender)

emp1=Employee()
emp2=Employee()
        
emp1.set_att("Anal","dev",20000,"male")
emp2.set_att("Noel","cyber analyst",30000,"male")

emp2.display_att()