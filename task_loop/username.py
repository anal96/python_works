# 2. Write a program to check login: If username and password match → "Login Successful" If username correct but password wrong → "Incorrect Password" Else → "User not found"

username= "anal"
password= "anal@123"

user=input("Enter the username...:")
passw=input("Enter the password..:")

if username == user and password == passw:
    print("Login sucessful")
elif username == user and password != passw:
    print("Incorrect password")
else:
    print("User not found")
    