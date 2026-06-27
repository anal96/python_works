"""
identity operator is used to check whether two variables refer to the same object in memory. It returns True if both operands refer to the same object, and False otherwise. The identity operators in Python are:
- `is`: Returns True if both operands refer to the same object.
"""
person_from_thrissur=["anal"]# if not in brackets it will be a string and in brackets it will be a list
# if not in bracket is will become true ,will point to the same memory location but in list it will point to different memory location
person_from_kochi=["anal"]

print(person_from_thrissur is person_from_kochi) # False