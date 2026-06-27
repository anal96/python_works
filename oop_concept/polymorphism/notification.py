class Notifiaction:#the different class are redfine the same method is called the method overriding
    def send(self,message):
        print("sending notiifaction",message)

class Email(Notifiaction):
    def send(self,message):
        print("Sending notifaction via email",message)
class Whatsapp(Notifiaction):
    def send(self,message):
        print("Sending notififcation via whatsapp",message)

email_instance=Email()
email_instance.send("Hi hello")

whatsapp_instance=Whatsapp()
whatsapp_instance.send("hi hello")