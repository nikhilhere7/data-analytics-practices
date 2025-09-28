# match-case statement- if there are many"elif" statement then we use this
# excute the code if a valve matches the "case"
# benefit:clean and synatx is more readable 

# let take th ex. of traditional 

def week(day):
    if day == 0:
        print("its monday")
    elif day == 1:
        print("its tuesday")
    elif day == 2:
            print("its tuesday")
    elif day == 3:
        print("its wednesday")
    else:
        print("day is invalid")

print(week(6))
# but herer there are lot of loop, now we use match-case,

def week(day):
     match day:
        case 1:
               return"it is monday"
        case 2:
               return"it is tuesday"
        case 3:
               return"it is wednesday"
        case 4:
               return"it is thrusday"
        case _:
               return"this is invalid"
print(week(1))

