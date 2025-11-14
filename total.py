item1 = input("Price of first item: ")
item2 = input("Price of second item: ")

print("Types before casting:", type(item1), type(item2))

item1 = float(item1)
item2 = float(item2)

total = item1 + item2

print("Total price:", total)
