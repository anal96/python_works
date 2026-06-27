number1=int(input("Enter the first number...:"))

number2=int(input("Enter the second number...:"))

operator=input("Enter the operator +, -, *, /...:")

match operator:

    case"+":print(f"{number1} + {number2} = {number1+number2}")
#f for formating the string and {} for the values to be formated in the string
    case"-":print(f"{number1} - {number2} = {number1-number2}")

    case"*":print(f"{number1} * {number2} = {number1*number2}")

    case"/":print(f"{number1} / {number2} = {number1/number2}")

    case _:print("Invalid operator")