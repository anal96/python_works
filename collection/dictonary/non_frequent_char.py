text="pythonprogrammingissimple"

char_count={}

for ch in text:
    if ch in char_count:
        char_count[ch]+=1
    else:
        char_count[ch]=1

for k,v in char_count.items():#for finding the non frequent character
    if v==1:
        print(k)

#mcq on monday
#list ,tuple,set,dictonary