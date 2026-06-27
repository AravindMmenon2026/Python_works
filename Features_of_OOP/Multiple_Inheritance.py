class Mother:
    def dance(self):
        print("mother dancing skill....")
class Father:
    def coding(self):
        print("father coding skill....")
class Child(Father,Mother):
    def singer(self):
        print("Child singing skill")

child_instance= Child()

child_instance.singer()
child_instance.coding()
child_instance.dance()

    
    