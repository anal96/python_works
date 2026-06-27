class Staff:
    def __init__(self,name,emp_id):
        self.name=name
        self.emp_id=emp_id

class Doctor(Staff):
    def __init__(self, name, emp_id,specaliation,fee,no_of_paitents):
        super().__init__(name, emp_id)
        self.specaliation=specaliation
        self.fee=fee
        self.no_of_paitents=no_of_paitents

    def earnings(self):
        print("no of earnings",self.fee * self.no_of_paitents)

paitent_instance=Doctor("noel",1243,"ortho",300,12)
paitent_instance.earnings()
