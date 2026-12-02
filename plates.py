def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(num):
    if not 2<=len(num)<=6:
        return False
    if not num[:2].isalpha():
        return False
    if not num.isalnum():
        return False
    #using the enumerate function which not only outputs the value but the index number along with it as well
    for index,number in enumerate(num):
        if number.isnumeric():
            if index=="0" and number=="0":
                return False
            elif num[index:].isnumeric():
                return True
            break
        


main()