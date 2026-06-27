"""
8. Store a correct OTP 5678.
   Ask user to enter OTP.
   Display "Verified" or "Invalid OTP".

"""


otp = 5678

user =int ( input("Enter the otp..:"))
if otp == user:
    print("verifed")
else:
    print("Invalid otp")