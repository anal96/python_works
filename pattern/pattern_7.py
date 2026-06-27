for r in range(1,7):
    for c in range(1,7):
        if r==1 or r==6 or c==1 or c==6 or r == c or r+c==7 :

            print("*",end="\t")
        else:

            print(" ",end="\t")

    print()