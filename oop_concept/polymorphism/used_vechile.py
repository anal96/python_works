class Vechile:
    def __init__(self):
        self.vechilelog=[]

    def post(self,**kwargs):
        self.vechilelog.append(kwargs)
        print("vechile log added sucessfully")

    def get(self):
        print(self.vechilelog)

    def retrive(self,id=None):
        data=[v for v in self.vechile.log if v.get("id")==id][0]
        print(data)
    def put(self,id=None,**kwargs):
        data=[v for v in self.vechilelog if v.get("id")==id][0]
        data.update(kwargs)
        print("the data is updated")

    def delete(self,id=None):
        data_del=[ v for v in self.vechilelog if v.get("id")==id][0]
        self.vechilelog.remove(data_del)
        print("the data is deleted")

vechile_instance=Vechile()
vechile_instance.post(id=1,name="suzuki",owner_type=2,running_km=32000,condition="good",location="Thrissur",model="dezire")
vechile_instance.post(id=2,name="suzuki",owner_type=1,running_km=30000,condition="good",location="Thrissur",model="Swfit")
vechile_instance.post(id=3,name="Honda",owner_type=1,running_km=52000,condition="good",location="Thrissur",model="City")
vechile_instance.post(id=4,name="toyota",owner_type=3,running_km=320000,condition="good",location="Thrissur",model="Innova")


vechile_instance.put(id=2,name="bmw",running_km=20000)
vechile_instance.delete(id=4)
vechile_instance.get()