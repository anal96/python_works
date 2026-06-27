def max(n):

    result =0 
    while(n!=0):

        digit = n%10

        if digit > result:

            result = digit

        n=n//10


    return result
print(max(340))