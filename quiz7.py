#get user input
day_input=input("Enter a day number(1-7):")
day_number=int(day_input)
#using the match_case statement
match day_number:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case  4:
        print("Thursday")
    case 5|6|7:
        print("looking forward to the weekend")
    case _:
        print("Invalid day number ")