# Versioon 1
"""
length = float(input("Sisesta inimese pikkus (cm): "))
weight = float(input("Sisesta inimese kaal (kg): "))

bmi = round(weight / (length / 100) ** 2, 2)
print("Inimese kehamassi indeks on " + str(bmi))
"""

# Versioon 2
print(
    "Inimese kehamassi indeks on",
    round(
        float(input("Sisesta inimese kaal (kg): "))
        / (float(input("Sisesta inimese pikkus (cm): ")) / 100) ** 2,
        2,
    ),
)
