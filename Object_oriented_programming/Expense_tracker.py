class Expensetracker:
    def __init__(self,name,phone,email):
        self.name=name
        self.phone=phone
        self.email=email
        self.transaction_log=list()
    
    def add_trans_log(self,purpose,amount,transaction_id):
        self.transaction_log.append({"purpose":purpose,"amount":amount,"transaction id":transaction_id})

    def list_trans(self):
        print(self.transaction_log)

    def summary(self):
        total_amount=[amount["amount"] for amount in self.transaction_log]
        print("total_amount",sum(total_amount))

        expense_summary={}
        for log in self.transaction_log:
            amount=log["amount"]
            purpose=log["purpose"]

            if purpose in expense_summary:
                expense_summary[purpose]+=amount
            else:
                expense_summary[purpose]=amount

        print("Expenses summary",expense_summary)

expense1=Expensetracker("Aravind",8281487670,"aravind.me34@gmail.com")
expense1.add_trans_log(purpose="breakfast",amount=82,transaction_id=5478)
expense1.add_trans_log(purpose="shoes",amount=829,transaction_id=5479)
expense1.add_trans_log(purpose="gym",amount=1575,transaction_id=5480)
expense1.add_trans_log(purpose="dinner",amount=210,transaction_id=5481)

expense1.list_trans()
expense1.summary()


         

    