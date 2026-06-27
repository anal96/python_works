# 1. Password Retry System
#   Ask the user to enter a password. Keep asking until they enter the correct password "python123".
num=input("Enter a password...")

password = "python123"

while(num != password):
    print("Wrong password, try again")
    
    num=input("Enter a password...")
print("Correct password")
