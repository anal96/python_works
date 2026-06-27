"""
# Count the number of occurrences of each character in a given word and store the counts in a dictionary.
"""


word="HELLO"

char_count={}#empty dictionary to store the character counts

for ch in word:
    if ch in char_count:
        char_count[ch]+=1# if the same value is present in the dictionary then it will add 1 to the existing value
    else:
        char_count[ch]=1# if the value is not present in the dictionary then it will add the key and assign the value as 1
print(char_count,)
