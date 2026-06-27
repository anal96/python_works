# 4. Write a program to classify a triangle based on sides: All equal → Equilateral Two equal → Isosceles All different → Scalene
a=int(input("enter first side..:"))
b=int(input("enter second side..:"))
c=int(input("enter third side..:"))



if a==b==c:
    print("Equilateral")
elif a==b or a==c or b==c:
    print("Isosceles")
else:
    print("Scalene")