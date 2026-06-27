class Vehicle:
    def __init__(self):
        self.vechile_list=[]
    
    def post(self,**kwargs):
        self.vechile_list.append(kwargs)

        print("vehicle added successfully")
    
    def get(self):
        print(self.vechile_list)
    
    def retrieve(self,id):
        data=[v for v in self.vechile_list if v["id"]==id][0]

        print(data)
    
    def put(self,id = None,**kwargs):
        data=[v for v in self.vechile_list if v["id"]==id][0]

        data.update(kwargs)
        print( "updated successfully")

    def delete(self,id=None):
        vehicle=[v for v in self.vechile_list if v["id"]==id][0]
        self.vechile_list.remove(vehicle)
        print("deleted successfully")
        
vechile_instance=Vehicle()

vechile_instance.post(id =1,name ="defender",owner_type=1,running_km=25000,condition="excellent",location="tcr",model="landrover")
vechile_instance.post(id =2,name ="Pajero",owner_type=1,running_km=74000,condition="excellent",location="tcr",model="mitsubishi")


vechile_instance.get()


vechile_instance.delete[2]
vechile_instance.retrieve[2]
