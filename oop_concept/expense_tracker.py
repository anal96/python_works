#expense teacker [name,phone,email,teanscation[{},{}]add_tranaction,list_transaction,summary()]
class Expensetracker:
    def __init__(self,name,phone,email):
        self.name=name
        self.phone=phone
        self.email=email
        self.transaction_log=list()

    def add_trans_log(self,purpose=None,amount=None,trans_id=None):
        self.transaction_log.append({"purpose":purpose,"amount":amount,"trans_id":trans_id})

    def list_trans(self):
        print(self.transaction_log)

    def summary(self):
        total_amount=[amount["amount"] for amount in self.transaction_log]
        print(sum(total_amount))

        expense_summary={}
        for log in self.transaction_log:
            amount=log["amount"]
            purpose=log["purpose"]

            if purpose in expense_summary:
                expense_summary[purpose]+=amount
            else:
                expense_summary[purpose]=amount

        print("expsense _summary",expense_summary)


expense1=Expensetracker("anal",7896325415,"anal@gmail.com")
expense1.add_trans_log(purpose="recharge",amount=300,trans_id=1234)
expense1.add_trans_log(purpose="petrol",amount=100,trans_id=4562)
expense1.add_trans_log(purpose="dress",amount=400,trans_id=7894)
expense1.add_trans_log(purpose="food",amount=300,trans_id=5468)
expense1.add_trans_log(purpose="movie",amount=150,trans_id=7584)
expense1.add_trans_log(purpose="movie",amount=150,trans_id=7484)


expense1.list_trans()
expense1.summary()