class Product:
    def __init__(self,name,price):
        self.name=name
        self.price=price

class ElectronicProduct(Product):
    def __init__(self, name, price,warranty):
        super().__init__(name, price)
        self.warranty=warranty
    
    def discount(self):
        discounted=self.price*(10/100)
        print("discounted price",self.price-discounted)

purchase_instacne=ElectronicProduct("phone",20000,1)
purchase_instacne.discount()