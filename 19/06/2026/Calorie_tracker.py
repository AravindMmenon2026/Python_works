class Calorie_Tracker:
    def __init__(self):
        self.foodlogs=[]

    def post(self,**log):
        self.foodlogs.append(log)
        print("foodlog added successfully...")

    def get(self):
        print(self.foodlogs)

    def retrive(self,id=None):
        data=[f for f in self.foodlogs if f ["id"]==0][0]
        print(data)
    
    def put(self,id=None,**log):
        food=[f for f in self.foodlogs if f ["id"]==0][0]
        food.update(log)
        print("foodlog has been updated...")

    def delete(self,id=None):
        food=[f for f in self.foodlogs if f ["id"]==0][0]
        self.foodlogs.remove(food)
        print("foodlog has been deleted")

Calorie_instance=Calorie_Tracker()
Calorie_instance.post(id =1,Name="Dosa",Calories=210,Meal_type="breakfast")
Calorie_instance.post(id =2,Name="biriyani",Calories=250,Meal_type="lunch")
Calorie_instance.post(id=3,Name="Porotta",Calories=270,Meal_type="Dinner")



Calorie_instance.get()
Calorie_instance.retrive(2)

#tasks
#usedVechile=CRUD(id,name,owner_type,kms_runned,condition,location,model)
#Expense_Crud
#Leads_Crud(ID,name,contact,course,status,source)

