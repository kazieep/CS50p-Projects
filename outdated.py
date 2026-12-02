calendar = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]
#take 2 different inputs
date = input("Date: ")
while True:
    try:
        #input for word month format
        first,YYYY= date.split(",")
        month,DD = first.split(" ")
        DD,YYYY = int(DD),int(YYYY)
        #making code case insenstive
        month = month.title()
        if DD<32:
            break
        else:
            date = input("Date: ")
            continue
    except ValueError:
        try:
            #input for numeric month format
            MM,DD,YYYY = date.split("/")
            MM,DD,YYYY = int(MM),int(DD),int(YYYY)
            if MM<13 and DD<32:
                break
            else:
                date = input("Date: ")
                continue
        except ValueError:
            date = input("Date: ")
            continue

try:
    # if month in word format
    MM = calendar.index(month)+1
    print(f"{YYYY}-{MM:02}-{DD:02}")
except NameError:
    # if month in numeric format
    print(f"{YYYY}-{MM:02}-{DD:02}")

