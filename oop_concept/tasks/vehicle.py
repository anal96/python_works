class Vehicle:
    def __init__(self,brand,model,ppd):

        self.brand=brand
        self.model=model
        self.ppd=ppd

class Car(Vehicle):
    def __init__(self, brand, model, ppd,fuel_type,no_of_days_run):
        super().__init__(brand, model, ppd)
        self.fuel_type=fuel_type
        self.no_of_days_run=no_of_days_run


    def rental_cost(self):
        print(self.ppd*self.no_of_days_run)

car_instance=Car("bmw","x5",1000,"petrol",5)
car_instance.rental_cost()