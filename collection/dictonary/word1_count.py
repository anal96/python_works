nums=[10,11,12,11,13,14,15]

dicti={}

for num in nums:

    dicti[num]=nums.count(num)# this will add new key value pair to the dictionary

print(dicti)

for k,v in dicti.items():
    if v>1:
        print(k)
    




