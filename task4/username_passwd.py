# 12. Login System with Attempt Limit
#     User gets only 3 attempts to enter correct username and password. If failed, display "Account Locked".

username="anal"

passwd="anal@123"

attempts =3

count =0 
while (count!=attempts):
    n =input("Enter the username..")
    m=input("Enter the password..")
    count+=1
    if n == username and m == passwd :
        
        print("Crt username and password , logined.")
        break
    else:
        print("worng passwd ..try again")
else:
    
    print("Account locked")