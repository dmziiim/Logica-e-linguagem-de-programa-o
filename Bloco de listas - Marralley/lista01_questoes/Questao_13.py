# Questao 13
t1 = float(input("Temperatura do sensor 1: ").replace(",", "."))
t2 = float(input("Temperatura do sensor 2: ").replace(",", "."))
t3 = float(input("Temperatura do sensor 3: ").replace(",", "."))

media = (t1 + t2 + t3) / 3

print(f"Temperatura media registrada: {media:.2f}")
