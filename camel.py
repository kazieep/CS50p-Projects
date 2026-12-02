
#isupper helps check if word has upper case true or not
def main():
    camel = input("camelCase: ")
    snake = ""
    for c in camel:
        if c.isupper():
            snake = snake + "_" + c.lower()
        else:
            snake += c

    print("snake:", snake)


main()