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