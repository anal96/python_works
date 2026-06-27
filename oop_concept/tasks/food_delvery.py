class Resturant:
    def __init__(self,name,location):
        self.name=name
        self.location=location

class Order(Resturant):
    def __init__(self, name, location,amount):
        super().__init__(name, location)
        self.amount=amount

    def delivery_charge(self):
        if self.amount>500:
            print("delvery charege is 50")

        else:
            print("Delivery charge is 100")

order_instacne=Order("maple","mannuthy",200)
order_instacne.delivery_charge()