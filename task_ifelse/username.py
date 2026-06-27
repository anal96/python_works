"""
6. Store a correct username "admin".
   Ask user to enter username and check if it matches.
   Display "Welcome" or "Invalid user".
"""
username="admin"

user = input("Enter the username...:")
if username == user:
    print("Welcome")
else:
    print("Invalid user")