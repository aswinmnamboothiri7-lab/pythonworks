class Expense_tracker:#expensetracker[name,phone,email,transactions(),list_transactions(),summary()]
    name: str
    phone:int
    email:str
    def __init__(self,name,phone,email,date):
        self.name= name
        self.phone=phone
        self.email=email
        self.date=date
        self.transactions_list=list()

    def add_transactions_list(self,name=None,phone=None,email=None,transactions=None,date=None):
        self.transactions_list.append({"name":name,"phone":phone,"email":email,"transactions":transactions,"date":date})
    def list_transactions(self):
        print(self.transactions_list)
    def summary(self):
        all_transactions=[lst["transactions"] for lst in self.transactions_list]
        print(sum(all_transactions))
        transaction_summary={}
        for lst in self.transactions_list:
            date=lst["date"]
            transactions=lst["transactions"]
            if date in transaction_summary:
                transaction_summary[date]+=transactions
            else:
                transaction_summary[date]=transactions
        print("transactions summary=",transaction_summary)
Expense_tracker_instance=Expense_tracker("aswin",8590022782,"aswinmnamboothiri7@gmail.com",17/6/2026)
Expense_tracker_instance.add_transactions_list(name="aswin",phone=8590022782,transactions=550,email="aswinmnamboothiri7@gmail.com,",date="17-6-2026")
Expense_tracker_instance.add_transactions_list(name="aswin",phone=8590022782,transactions=590,email="aswinmnamboothiri7@gmail.com,",date="17-6-2026")
Expense_tracker_instance.add_transactions_list(name="aswin",phone=8590022782,transactions=350,email="aswinmnamboothiri7@gmail.com,",date="18-6-2026")
Expense_tracker_instance.add_transactions_list(name="aswin",phone=8590022782,transactions=5150,email="aswinmnamboothiri7@gmail.com,",date="18-6-2026")
Expense_tracker_instance.add_transactions_list(name="aswin",phone=8590022782,transactions=510,email="aswinmnamboothiri7@gmail.com,",date="19-6-2026")
Expense_tracker_instance.summary()


    



