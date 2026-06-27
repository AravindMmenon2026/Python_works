class Notification:
    def send(self,message):
        print("sending notification",message)
class Email(Notification):
    def send(self,message):
        print("sending msg via email",message)
class Whatsapp(Notification):
    def send(self,message):
        print("sending msg via wa",message)
    
email_instance=Email()
email_instance.send("you have an interview")
wa_instance=Whatsapp()
wa_instance.send("you have an interview tomorrow")
