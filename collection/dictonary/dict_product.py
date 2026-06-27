prod={"id":1234,"title":"shoe","price":500,"category":"footwear"}

# print(prod["price"])#500

# print(prod["category"])#footwear

# print(prod["id"])#1234


for k in prod:

    print(k,"==",prod[k])# k is print the key value 
    # prod[k] is print the value of the key


#for updating key value
#the key value is updating by using the key name and assign new value to it
prod["price"]=600
print(prod)

#objname[key]=value for adding / updating the key value pair in dictonary
#for adding new key value pair
prod["color"]="red"
print(prod)
