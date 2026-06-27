# text = "Hello World"
      # 012345678910

# position = text.index("o")#index method# index method willbr retun error if the specified character or substring is not found in the string. In this case, it will return an error because "java" is not present in "Hello World".

# position = text.find("java")#-1 will be returned if the specified character or substring is not found in the string. In this case, it will return -1 because "java" is not present in "Hello World".

# position = text.rfind("o")#will find the right side /last of the string and return the index of the last occurrence of the specified character or substring in the string. In this case, it will return 7, which is the index of the last "o" in "Hello World".

# print(position)#shows the position of the last occurrence of the specified character or substring in the string. In this case, it will return 7, which is the index of the last "o" in "Hello World".

# text = "Hello World"

# frequency = text.count("o")#count method will return the number of times the specified character or substring appears in the string. In this case, it will return 2, which is the number of times "o" appears in "Hello World".

# print(frequency) #shows the number of times the specified character or substring appears in the string. In this case, it will return 2, which is the number of times "o" appears in "Hello World".

text = "@python programming@"

strip_text = text.strip("@")#removes the space and specidef char from right and left of the string. In this case, it will remove "@" from the beginning and end of "@python programming@", resulting in "python programming".

print(strip_text) # removes the specified characters from the beginning and end of the string. In this case, it will remove "@" from the beginning and end of "@python programming@", resulting in "python programming".

