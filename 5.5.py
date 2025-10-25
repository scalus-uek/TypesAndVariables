before = float(input("Enter price: "))
discount = float(input("Enter discount %: "))
after = before * (1 - (discount / 100))

print("Price with discount {:.2f}".format(after))
print("Reduction: {:.2f}".format(abs(after - before)))