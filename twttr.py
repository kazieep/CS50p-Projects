vowels = ["a","e","i","o","u"]
full = input("Input: ").lower()
short = ""
waste = ""
for char in full:
    if char not in vowels:
        short += char
    else:
        waste += char

print(short.capitalize())