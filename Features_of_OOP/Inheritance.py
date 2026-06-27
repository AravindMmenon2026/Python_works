"""
Inheritance: child class that acquires the properties and methods from parent class

"""

class Parent:
    def car(self):
        print("Glanza")

class Child(Parent):
    def scooter(self):
        print("Activa")

child_instance=Child()
child_instance.scooter()
child_instance.car()


    