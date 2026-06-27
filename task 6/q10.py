# 10. Vowel Filter
# Using list comprehension, extract only vowels from a string.

text = "luminar technolab"
vowels="aeiou"
vowels_only=[ch for ch in text if ch in vowels]
print(vowels_only)