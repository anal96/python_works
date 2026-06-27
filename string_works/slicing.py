"""
Slicing is a powerful technique in Python that allows you to extract a portion of a string (or any sequence) by specifying a range of indices. The syntax for slicing is as follows:
string[start:stop:step]
"""

text ="Hello, world!"
    #  0123456789012
# portion = text[7:12]#to get exact part of the string we +1 to the last index 

# portion =text[:5]#to get the first part of the string we can leave the start index empty

# portion =text[7:]#to get the last part of the string we can leave the stop index empty

# portion =text[:]# to get the whole string we can leave both start and stop index empty

portion =text[::-1]# to reverse the string we can use a step of -1
print(portion)

