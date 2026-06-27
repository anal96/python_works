note ="zz"

magazine ="Difficult English words often involve complex spelling, unique pronunciation,"

container_word = True
for ch in note:
    
    if magazine.find(ch)==-1:

        container_word =False

        break

print(container_word)

