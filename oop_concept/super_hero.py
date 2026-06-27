class SuperHero:

    def __init__(self,name,powers,universe):
        self.name=name
        self.powers=powers
        self.universe=universe
    def disp_attr(self):
        print(f"name: {self.name}, powers: {self.powers},universe: {self.universe}")

super_hero1=SuperHero("minnalmurali","run,fly","basil")

super_hero1.disp_attr()