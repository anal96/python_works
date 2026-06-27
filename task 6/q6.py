# 6. Filter Positive Numbers
# Using list comprehension, create a list containing only positive numbers.

nums = [-10, 5, -3, 8, 0, 12]
postive=[num for num in nums if num>0]
print(postive)