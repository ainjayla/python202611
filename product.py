# Versioon 1
"""
product = input("Sisesta toote nimi: ").lower()

if product == "maasikas":
    print(product.capitalize() + " maksab " + str(5.00) + " eurot kilo")
else:
    print("Sellist toodet meil pole müügil")
"""

# Versioon 2 ja 3 ja 4
products = {"maasikas": 5.0, "vaarikas": 5.5, "mustikas": 6.2}

name = input("Sisesta toote nimi: ").lower()

(
    print(name.capitalize(), products[name], "€")
    if name in products
    else print("Meil ei ole sellist toodet")
)
