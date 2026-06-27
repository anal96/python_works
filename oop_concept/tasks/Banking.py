class BankAccount():
    def __init__(self,accnum,holdername,bal):
        self.accnum=accnum
        self.holdername=holdername
        self.bal=bal

class Savingacc(BankAccount):
    def __init__(self, accnum, holdername, bal,int_rate):
        super().__init__(accnum, holdername, bal)
        self.int_rate=int_rate

    def balance(self):
        intrest_amt=self.bal*(self.int_rate/100)
        self.bal+=intrest_amt
        print("The bal amt is ", self.bal)

accunt_instance=Savingacc(123345,"anal",1000,7)
accunt_instance.balance()
