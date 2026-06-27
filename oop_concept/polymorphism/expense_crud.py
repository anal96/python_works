class Expenses:
    def __init__(self):
        self.expenses_log=[]

    def post(self,**kwargs):
        self.expenses_log.append(kwargs)
        print("the data added sucessfully")

    def get(self):
        print(self.expenses_log)

    def retrive(self,id=None):
        data=[ e for e in self.expenses_log if e.get("id")==id][0]
        print(data)

    def put(self,id=None,**kwargs):
        data=[e for e in self.expenses_log if e.get("id")==id][0]
        data.update(kwargs)
        print("the data updated")

    def delete(self,id=None):
        data=[e for e in self.expenses_log if e.get("id")==id][0]
        self.expenses_log.remove(data)
        print("the data is deleted")

expenses_instance=Expenses()
expenses_instance.post(id=1,purpose="petrol",amount=200,)
expenses_instance.post(id=2,purpose="movie",amount=150,)
expenses_instance.post(id=3,purpose="food",amount=100,)
expenses_instance.post(id=4,purpose="recharge",amount=300,)

expenses_instance.put(id=1,purpose="disel",amount=500)
expenses_instance.delete(id=3)
expenses_instance.get()