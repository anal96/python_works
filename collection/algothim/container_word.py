magazine="panamacanal"

note="man"

# set_magazine=set(magazine)

# set_note=set(note)

# print(set_note.issubset(set_magazine))#true

for i in note:
    if i not in magazine:
        print(" not ransom note")
        break
else:
    print(" ransome note")