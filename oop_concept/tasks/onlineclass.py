class Parent:
    def __init__(self,username,email):
        self.username=username
        self.email=email
    def display(self):
        print(self.username,self.email)    
class Student(Parent):
    def __init__(self, username, email,coursename,progresspercentage):
        super().__init__(username, email)
        self.coursename=coursename
        self.progresspercentage=progresspercentage
        
    def display_detail(self):
        print(self.coursename,self.progresspercentage)
        if self.progresspercentage>=100:
            print("course complted")
        else:
            print("cousre not compltted")
        

Student_instance=Student("anal12","anal@gmail.com","python",100)
Student_instance.display_detail()


