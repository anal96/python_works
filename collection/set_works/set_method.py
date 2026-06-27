"""
union() method returns a set that contains the union of sets. The union of two sets is the set of all items from both sets, without duplicates. The syntax for using the union() method is as follows:
set1.union(set2)

intersection() method returns a set that contains the intersection of sets. The intersection of two sets is the set of items that are common to both sets. The syntax for using the intersection() method is as follows:
set1.intersection(set2)

difference() method returns a set that contains the difference of sets. The difference of two sets is the set of items that are present in one set but not in the other set. The syntax for using the difference() method is as follows:
set1.difference(set2)


superset() method returns True if the set is a superset of the other set. The syntax for using the superset() method is as follows:
set1.issuperset(set2)

subset() method returns True if the set is a subset of the other set. The syntax for using the subset() method is as follows:
set1.issubset(set2)
"""

set_a={10,20,30,40}
set_b={30,40,100,200}


union_set=set_a.union(set_b)# find compare both
print("union of set_a and set_b is ",union_set)# this will compare both sets and return all the unique elements from both sets remove duplicates

intersection_set=set_a.intersection(set_b)#find common elements
print("intersection of set_a and set_b is ",intersection_set)# this will compare both sets and return only the common elements from both sets

difference_set=set_a.difference(set_b)# find elements in set_a but not in set_b
print("difference of set_a and set_b is ",difference_set)# this will compare both sets and return elements that are in set_a but not in set_b

print(set_a.issuperset(set_b))#False  # this will check if set_a is a superset of set_b, which means that all elements of set_b are also present in set_a. In this case, it will return False because set_b contains elements (100 and 200) that are not present in set_a.

print(set_b.issubset(set_a))#False # this will check if set_b is a subset of set_a, which means that all elements of set_b are also present in set_a. In this case, it will return False because set_b contains elements (100 and 200) that are not present in set_a.