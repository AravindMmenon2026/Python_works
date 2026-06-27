class Employee:
    def __init__(self,name,id,department):
        self.name=name
        self.id=id
        self.department=department
    def display(self):
        print(self.id,self.name,self.department)

class Developer(Employee):
    def __init__(self,name,id,department,programming_language,frame_work):
        super().__init__(name,id,department)
        self.programming_language=programming_language
        self.frame_work=frame_work
    def display_Developer(self):
        print(self.programming_language,self.frame_work)

Developer_instance=Developer("Aravind",234,"developer","PYTHON","data science")
Developer_instance.display_Developer()
Developer_instance.display()

        
