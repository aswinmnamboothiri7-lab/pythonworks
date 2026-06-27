class Dietlens:#expensetracker[name,phone,email,transactions(),list_transactions(),summary()]
    def __init__(self,name,age,weight,height,gender):
        self.name=name
        self.age=age
        self.weight=weight
        self.height=height
        self.gender=gender
        self.food_logs=list()
    def add_food_logs(self,name=None,calorie=None,meal_type=None):
        self.food_logs.append({"name":name,"calorie":calorie,"meal_type":meal_type})
    def list_food_logs(self):
        print(self.food_logs)
    def summary(self):
        all_calories=[log["calorie"]for log in self.food_logs]
        print(sum(all_calories))
        meal_summary={}
        for log in self.food_logs:
            meal_type= log["meal_type"]
            calorie=log["calorie"]
            if meal_type in meal_summary:
                meal_summary[meal_type]+=calorie
            else:
                meal_summary[meal_type]=calorie
        print("meal type calorie",meal_summary)



Dietlens_instance=Dietlens("aravind",22,78,174,"male")
Dietlens_instance.add_food_logs(name="puttu",calorie=120,meal_type="breakfast")
Dietlens_instance.add_food_logs(name="dosa",calorie=140,meal_type="breakfast")
Dietlens_instance.add_food_logs(name="fried rice",calorie=220,meal_type="lunch")
Dietlens_instance.add_food_logs(name="chappathi",calorie=180,meal_type="dinner")
Dietlens_instance.list_food_logs()
Dietlens_instance.summary()