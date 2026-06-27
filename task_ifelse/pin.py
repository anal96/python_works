"""
7. Store a correct PIN 1234.
   Ask the user to enter PIN.
   Display "Access granted" or "Wrong PIN".

"""

pin = 1234

user = int(input("Enter the pin..:"))
if pin == user:
    print("Acess granted")
else:
    print("Wrong pin")