def alnum(n):
    count =0

    for ch in n:
        if ch.isalnum():

            count +=1

    return count
print(alnum("abc123"))#6
print(alnum("abc"))#3