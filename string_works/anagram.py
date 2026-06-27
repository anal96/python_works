word1 = "listen"

word2 = "silent"

anagram = True

for ch in word1:

    if word1.count(ch)!= word2.count(ch):#count method will return the number of times the specified character or substring appears in the string. 
        # In this case, it will compare the count of each character in word1 with the count of the same character in word2. If the counts are not equal for any character, it means that word1 and word2 are not anagrams, and the variable anagram will be set to False.

        anagram = False

        break
    
print(anagram)
