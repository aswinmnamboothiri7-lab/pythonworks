class CalorieTracker:
    def __init__(self):
        self.foodlogs=[]
    def post(self,**logs):
        self.foodlogs.append(logs)
    def get(self):
        print(self.foodlogs)
    def retrieve(self,id=None,**logs):
        data=[f for f in self.foodlogs if f["id"]==id][0]
        print(data)
    def put(self,id=None,**logs):
        food=[f for f in self.foodlogs if f["id"]==id][0]
        food.update(logs)
        print("food has been updated")
    def delete(self,id=None):
        food=[f for f in self.foodlogs if f["id"]==id][0]
        self.foodlogs.remove(food)
calorie_instance=CalorieTracker()
