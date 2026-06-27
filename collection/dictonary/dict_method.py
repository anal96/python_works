"""
dict_method 
keys(self) shows all the keys in the dictionary.
values(self) shows all the values in the dictionary.
items(self) shows all the key-value pairs in the dictionary.
"""

roman={
    "I":1,
    "v":5,
    "X":10,
    "L":50,
    "C":100,
    "D":500,
    
}
roman["M"]=1000# this will add new key value pair to the dictionary



for k in roman.keys():# this will print all the keys in the dictionary
    print(k)

for v in roman.values():# this will print all the values in the dictionary
    print(v)

for k,v in roman.items():# this will print all the key-value pairs in the dictionary
    print(k,v)