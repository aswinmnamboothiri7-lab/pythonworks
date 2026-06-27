class Notification:
    def send(self,message):
        print("sending message ",message)
class Email(Notification):
    def send(self,message):
        print("sending message via email",message)
class Whatsapp(Notification):
    def send(self,message):
        print("sending message via whatsapp",message)
Whatsapp_instance=Whatsapp()
Whatsapp_instance.send("you have an interview tomorrow")
Email_instance=Email()
Email_instance.send("you have a interview tomorrow")