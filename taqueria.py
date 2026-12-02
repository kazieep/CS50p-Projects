menu = {
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
}

def alternate():
    Total = 0
    try:
        item = input("Item: ").title()
    except KeyError:
        print("Not Available")
    while True:
        try:
            Total += menu[item]
            payable = round(Total,2)
            output = input(f"Total: ${payable}\nItem: ")
        except EOFError:
            break

def main():
    while True: 
        try:
            item = input("Item: ").title()
            Total += menu[item]
            payable = round(Total,2)
            print(f"Total: {payable}")
        except KeyError:
            print("Incorrect Input")
        except EOFError:
            print()
            break

        
alternate()