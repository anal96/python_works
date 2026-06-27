"""
text ="abcdefgh"
alternative char in the string is "aceg"
what is alternative char in the string? = to get the alternative characters from the string we can use slicing with a step of 2 and leave the start and stop index empty
"""

text ="abcdefgh"#0+2=2,2+2=4,4+2=6
#      01234567
print(text[::2])#to get the alternative characters from the string we can use slicing with a step of 2 and leave the start and stop index empty