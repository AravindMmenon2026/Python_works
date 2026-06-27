class Grandparents:
    def properties(self):
        print("grandparents properties")

class Parents(Grandparents):
    def house(self):
        print("parents house")

class Child(Parents):
    def social_media_account(self):
        print("child social media account")

child_instance=Child()

child_instance.social_media_account()
child_instance.house()
child_instance.properties()
