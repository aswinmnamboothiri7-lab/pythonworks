class ExpenseTracker:
    def __init__(self):
        self.ExpenseTracker=[]
    def post(self,**Expense):
        self.ExpenseTracker.append(Expense)
    def get(self):
        print(self.ExpenseTracker)
    def retrieve(self,id=None,**Expense):
        data=[ e for e in self.ExpenseTracker if e["id"]==id][0]
        print(data)
    def put(self,id=None,**Expense):
        data=[e for e in self.ExpenseTracker if e["id"]==id][0]
        data.update(Expense)
    def delete(self,id=None):
        data=[e for e in self.ExpenseTracker if e["id"]==id][0]
        self.ExpenseTracker.remove(data)
expense_instance=ExpenseTracker
expense_instance.post(id=1,iem="milk",amount=28)
expense_instance.post(id=1,iem="newspaper",amount=10)
expense_instance.post(id=1,iem="petrol",amount=230)
expense_instance.post(id=1,iem="grocery",amount=150)
expense_instance.post(id=1,iem="snacks",amount=50)
expense_instance.get()
