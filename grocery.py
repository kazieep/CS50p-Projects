grocery = {}
def main():
    while True:
        try:
            items = input("Item: ").upper()
            if items in grocery:
                grocery[items]+=1
            else:
                grocery.update({items:items.count(items)})

        except EOFError:
            break
    sorted_dict = dict(sorted(grocery.items()))
    for products in sorted_dict:
        print(sorted_dict[products], products)
main()

