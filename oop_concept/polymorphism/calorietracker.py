class CalorieTracker:
    def __init__(self):
        self.foodlog=[]

    def post(self,**kwargs):
        self.foodlog.append(kwargs)
        print("food log added sucessfully")

    def get(self):
        print(self.foodlog)

    def retrive(self,id=None):
        data=[f for f in self.foodlog if f.get("id")==id][0]
        print(data)

    def put(self,id=None,**kwargs):
        data=[f for f in self.foodlog if f.get("id")==id ][0]
        data.update(kwargs)
        print("the data is updated")


    def delete(self,id=None):
        data_del=[f for f in self.foodlog if f.get("id")==id][0]
        self.foodlog.remove(data_del)
        print("the data is deleted")

food_instance=CalorieTracker()
food_instance.post(id=1,title="puttu",meal_type="breakfast",calorie=120)
food_instance.post(id=2,title="meals",meal_type="lunch",calorie=120)
food_instance.post(id=3,title="tea",meal_type="evening",calorie=120)
food_instance.post(id=4,title="puttu",meal_type="breakfast",calorie=120)

food_instance.put(id=3,title="sadha",calorie=180)
   
food_instance.delete(id=3)
food_instance.get()

"""
Task for monday
used_vechile crud (id,name,ownertype,runningkm,conditon,location,model)
expense crud
leads cruds(id,name,conatchinfo,status,source)
"""
