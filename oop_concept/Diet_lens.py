class DietLens:
    def __init__(self,name,age,height,weight,gender):
        self.name=name
        self.age=age
        self.height=height
        self.weight=weight
        self.gender=gender
        self.food_logs=list()
    def add_food_log(self,name=None,calories=None,meal_type=None):
        self.food_logs.append({"name":name,"calories":calories,"meal_type":meal_type})

    def list_food_log(self):
        print(self.food_logs)

    def summary(self):
        all_calories=[log["calories"] for log in self.food_logs]
        print(sum(all_calories))

        meal_summary={}
        for log in self.food_logs:
            meal_type=log["meal_type"]

            calories=log["calories"]
            
            if meal_type in meal_summary:
                meal_summary[meal_type]+=calories
            else:
                meal_summary[meal_type]=calories

        print("meal type summary",meal_summary)
    

diet_lens_instances=DietLens("Anal",21,160,70,"male")
diet_lens_instances.add_food_log(name="puttu",calories=180,meal_type="breakfast")
diet_lens_instances.add_food_log(name="rice",calories=220,meal_type="breakfast")
diet_lens_instances.add_food_log(name="meals",calories=220,meal_type="lunch")
diet_lens_instances.add_food_log(name="chappti",calories=180,meal_type="dinner")

diet_lens_instances.list_food_log()
diet_lens_instances.summary()

#expense teacker [name,phone,email,teanscation[{},{}]add_tranaction,list_transaction,summary()]
