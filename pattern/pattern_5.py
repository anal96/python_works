"""
1 2 3 4   1 and 3 are odd and 2 and 4 are even
@ # @ # 
@ # @ #
@ # @ #

"""

for r in range(1,4):
    for c in range(1,5):
        if c%2==0:
            print("#",end="\t")
        else:
            print("@",end="\t")
    print()