class Leads:
    def __init__(self):
        self.leads_log=[]

    def post(self,**kwargs):
        self.leads_log.append(kwargs)
        print("data added")

    def get(self):
        print(self.leads_log)

    def retrive(self,id=None):
        data=[l for l in self.leads_log if l.get("id")==id][0]
        print(data)

    def put(self,id=None,**kwargs):
        data=[l for l in self.leads_log if l.get("id")==id][0]
        data.update(kwargs)
        print("the data is updated")

    def delete(self,id=None):
        data=[l for l in self.leads_log if l.get("id")==id][0]
        self.leads_log.remove(data)
        print("the data is deleted")

leads_instance=Leads()
leads_instance.post(id=1,name="anal",contact_info=7865889,status="active",source="instagram")
leads_instance.post(id=2,name="Fayiz",contact_info=8658994,status="active",source="youtube")
leads_instance.post(id=3,name="noel",contact_info=7865889,status="active",source="poster")
leads_instance.post(id=4,name="amal",contact_info=7865889,status="active",source="news")

leads_instance.put(id=3,name="noel_babu")
leads_instance.delete(id=4)
leads_instance.get()