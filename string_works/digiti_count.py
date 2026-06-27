def digit_count(text):
    count =0

    for char in text:

        if char.isdigit():

            count+=1


    return count

print(digit_count("abc123"))#3
print(digit_count("abc"))#0


#task 
# alum_num count find ?

