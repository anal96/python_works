def is_prime(n):

    result = True

    for i in range(2,n):

        if n%i==0:

            result = False

            break

    return result

print(is_prime(5))
print(is_prime(12))
