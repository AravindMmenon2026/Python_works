class  Superhero:
    def __init__(self,name,powers,universe):
        self.name=name
        self.powers=powers
        self.universe=universe
    def display_attrs(self):
        print(self.name,self.powers,self.universe)
    
        

hero_instance=Superhero("Spiderman","web shooter","marvel")
hero_instance2=Superhero("Bruce Wayne","Dark Knight","DC")
hero_instance.display_attrs()
hero_instance2.display_attrs()
