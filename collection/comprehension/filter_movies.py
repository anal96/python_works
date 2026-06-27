movies={
    "kgf":10,
    "arm":9,
    "abcd":7,
    "bahubali":8,
    "vazha1":9,
    "vazha2":10 
}
#display movies rating >8
#[kgf,arm,bahubali,vazha1]

rating=[k for k,v in movies.items() if v>8]
print(rating)


laptop={
    "name":"lenovo",
    "brand":"msi",
    "color":"black",
    "ram":16,
    "price":45000
}




movies_db=[
    {"name":"kgf","rating":10,"year":2021,"lang":"malayalam","type":"action"},
    {"name":"vazha1","rating":8,"year":2022,"lang":"malayalam","type":"action,comdey"},
    {"name":"vazha2","rating":10,"year":2026,"lang":"malayalam","type":"action,comdey"},
    {"name":"kgf2","rating":10,"year":2022,"lang":"malayalam","type":"action"},
    {"name":"rrr","rating":9,"year":2020,"lang":"tamil","type":"action"},
    {"name":"bahubali","rating":10,"year":2021,"lang":"malayalam","type":"action"}

]

for m in movies_db:
    print(m)