'''
tuple is a collection data type which is ordered and unchangeable. It is used to store multiple items in a single variable.
Tuples are written with round brackets () and the items are separated by commas. The syntax for creating a tuple is as follows:
tuple_name = (item1, item2, item3, ...)
Tuples can contain any type of data, including integers, floats, strings, and even other

methods
count(self,element) method is used to count the number of occurrences of an element in the tuple. It takes a single argument which is the element to be counted. The syntax for using count() method is as follows:
index(self,element) method is used to find the index of the first occurrence of an element in the tuple. It takes a single argument which is the element to be searched. The syntax for using index() method is as follows:
tuple_name.count(element)
tuple_name.index(element)
'''
tp =(10,20,30,20,40)

print(tp.index(30))#2 index position of 30 is 2

print(tp.count(20))#2 number of times 20 is present in the tuple is 2
