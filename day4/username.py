db_username="django@123"

db_password="password@123"

username = input("Enter your username: ")
password = input("Enter your password: ")

if username == db_username and password == db_password:
    print("Acess granted")

else:
    print("Acess denied")