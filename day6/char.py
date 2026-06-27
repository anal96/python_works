char=input("Enter the character...:").lower() #for converting the character to lower case

match char:
    case 'a'|'e'|'i'|'o'|'u': print("Vowel")

    case _:print("Consonant")
            