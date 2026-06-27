class Leads:
    def __init__(self):
        self.leads=[]
    def post(self,**kwargs):
        self.leads(kwargs)
    def get(self):
        print(self.leads)
    def retrieve(self,id=None,**kwargs):
        data=[l for l in self.leads if l["id"]==id][0]
        print(data)
    def put(self,id=None,**kwargs):
        data=[l for l in self.leads if l["id"]==id][0]
        data.update(kwargs)
    def delete(self,id=None):
        data=[l for l in self.leads if l["id"]==id][0]
        self.leads.remove(data)
lead_instance=Leads()
lead_instance.post(id=1,name="aswin",
        