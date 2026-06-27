class Dietens:
    def __init__(self,name,age,weight,height,gender):
        self.name=name
        self.age=age
        self.weight=weight
        self.height=height
        self.gender=gender
        self.food_logs=list()
    def add_food_logs(self,name,calories,meal_type):
        self.food_logs.append({"name":name,"calories":calories,"meal_type":meal_type})
    def list_food_logs(self):
        print(self.food_logs)
    def summary(self):
        all_calories = [log["calories"]for log in self.food_logs]
        print(sum(all_calories))

        meal_summary={}
        for log in self.food_logs:
            meal_type=log["meal_type"]
            calorie=log["calories"]

            if meal_type in meal_summary:
                meal_summary[meal_type]+=calorie
            else:
                meal_summary[meal_type]=calorie
        print("meal type summary",meal_summary)        

diet_lense_instance=Dietens("Aravind",23,85,185,"Male")

diet_lense_instance.add_food_logs(name="dosa",calories=210,meal_type="break_fast")
diet_lense_instance.add_food_logs(name="dosa",calories=210,meal_type="break_fast")
diet_lense_instance.add_food_logs(name="meals",calories=200,meal_type="lunch")
diet_lense_instance.add_food_logs(name="meals",calories=200,meal_type="lunch")
diet_lense_instance.add_food_logs(name="fried chicken",calories=250,meal_type="snacks")
diet_lense_instance.add_food_logs(name="shake",calories=300,meal_type="dinner")
diet_lense_instance.add_food_logs(name="shake",calories=300,meal_type="dinner")
        
diet_lense_instance.list_food_logs()
diet_lense_instance.summary()