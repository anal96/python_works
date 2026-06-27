trip={
    "anal":2000,
    "aravind":1800,
    "aswin":1500,
    "jisthis":1700
}

trip["rohan"]=1600# adding new key and value to the dictonary
print(trip)

trip["anal"]+=1000# update the value of anal by adding 1000 to the existing value
print(trip)

for k in trip:
    print(k,"==",trip[k])


total =0
for k in trip:
    v=trip[k]
    total+=v
print("total amount spent on trip is ",total)