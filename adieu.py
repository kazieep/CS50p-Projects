import inflect
p = inflect.engine()

names = []
try:
    while True:
        name = input("Name: ")
        names.append(name)
except EOFError:
    print("\nAdieu, adieu, to", p.join(names))