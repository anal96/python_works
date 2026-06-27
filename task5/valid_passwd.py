# 11. Password Validator
#     Write a function to validate password rules such as minimum length and numbers.
def passwd_valid(n):
    
    has_digit =False
    
    for ch in n:
        if ch.isdigit():
            has_digit =True
            
    if len(n)<8:
            
        return "passwd is too short.."
        
    elif has_digit == False:
            
        return "Passwd should contain numbers"
            
    else:
            
        return "vaild passwd"
            
print(passwd_valid("anal1234"))