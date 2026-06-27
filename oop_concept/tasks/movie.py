class Movie:
    def __init__(self,name,duration):
        self.name=name
        self.duration=duration

class Booking(Movie):
    def __init__(self, name, duration,no_of_tickets,ticket_price):
        super().__init__(name, duration)
        self.no_of_tickets=no_of_tickets
        self.ticket_price=ticket_price

    def total(self):
        print("total booking amount",self.no_of_tickets*self.ticket_price)

booking_instance=Booking("Thudarum",2.59,120,150)
booking_instance.total()