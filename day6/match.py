day=input("Enter the day letter...:")

match day:
    case"s": print("Sunday")

    case"m": print("Monday")

    case"t": print("Tuesday")

    case"w":print("Wensday")

    case"T":print("Thursday")

    case"f":print("Friday")

    case"S":print("Saturday")

    case _:print("Invalid day")