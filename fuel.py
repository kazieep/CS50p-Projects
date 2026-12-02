def main():
    while True:
        try:
            num,den = input("Fraction: ").split("/")
            x,y=int(num),int(den)
            if x <= 0 or x>y: # check numerator
                print("invalid input")
                continue
            convert_fraction(x,y)
        except ValueError:
            print("Invalid input")
        except ZeroDivisionError:
            print("Denominator cannot be 0")
        else:
            break

    percentage = convert_fraction(x,y)
    if percentage<2:
        print("E")
    elif percentage>98:  
        print("F")
    else:
        print(f"{convert_fraction(x,y)}%")  


def convert_fraction(a,b):
    return a/b*100
main()
