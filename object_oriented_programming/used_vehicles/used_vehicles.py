class UsedVehicles:
    def __init__(self):
        self.UsedVehicles=[]
    def post(self,**vehicles):
        self.UsedVehicles.append(vehicles)
    def get(self):
        print(self.UsedVehicles)
    def retrieve(self,id=None,**vehicles):
        data=[v for v in self.UsedVehicles if v["id"]==id][0]
        print(data)
    def put(self,id=None,**vehicles):
        data=[v for v in self.UsedVehicles if v["id"]==id][0]
        data.update(vehicles)
    def delete(self,id=None):
        data=[v for v in self.UsedVehicles if v["id"]==id][0]
        self.UsedVehicles.remove(data)
vehicle_instance=UsedVehicles()
vehicle_instance.post(id=1,name="baleno",ownership=1,odo=27000,condition="verygood",location="thrissur",model=2017,rate=300000)
vehicle_instance.post(id=2,name="swift",ownership=4,odo=27000,condition="belowaverage",location="thrissur",model=2007,rate=70000)
vehicle_instance.post(id=3,name="i20",ownership=3,odo=27000,condition="average",location="thrissur",model=2009,rate=180000)
vehicle_instance.post(id=4,name="brezza",ownership=1,odo=27000,condition="good",location="thrissur",model=2018,rate=500000)
vehicle_instance.post(id=5,name="activa",ownership=1,odo=27000,condition="good",location="thrissur",model=2017,rate=30000)
vehicle_instance.post(id=6,name="tatasafari",ownership=2,odo=27000,condition="verygood",location="thrissur",model=2019,rate=1000000)
vehicle_instance.get()