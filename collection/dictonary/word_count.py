word=["hello","hai","hai","hai","hello"]

word_count={}

for w in word:
    if w in word_count:
        word_count[w]+=1# if the same value is present in the dictionary then it will add 1 to the existing value
    else:
        word_count[w]=1# if the value is not present in the dictionary then it will add the key and assign the value as 1
print(word_count)
