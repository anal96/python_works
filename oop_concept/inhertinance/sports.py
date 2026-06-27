class Sports:
    def __init__(self,name):
        self.name=name

class Cricket(Sports):#inhert the parent class
    def __init__(self, name,players,format):
        super().__init__(name)#for calling the constctor of the parent class
        self.players=players
        self.format=format

    def display_cricket(self):
        print(self.name,self.players,self.format)

cricket_instnace=Cricket("Cricket",11,"od1")
cricket_instnace.display_cricket()