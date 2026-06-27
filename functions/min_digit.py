def min_digit(n):

    result = n%10

    
    while n!=0:

        digit = n%10
        
        if digit < result:
                
                    

                result = digit

        n=n//10


    return result

print(min_digit(123))
print(min_digit(564))