
"""
r=1 ,c=1
 ***** 
*     *
*     *
***** r=4 c=3
"""

for r in range(1,5):
    for c in range(1,4):
        if r==1 or r==4 or c==1 or c==3:
            print("*",end="\t")
        else:
            print(end="\t")
    print()