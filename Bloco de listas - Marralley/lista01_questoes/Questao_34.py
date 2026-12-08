# Questao 34
import math

a = float(input("Coeficiente a: ").replace(",", "."))
b = float(input("Coeficiente b: ").replace(",", "."))
c = float(input("Coeficiente c: ").replace(",", "."))

if a == 0:
    print("Com a = 0 a equacao nao e do segundo grau.")
else:
    delta = b ** 2 - 4 * a * c
    print(f"Delta = {delta}")

    if delta < 0:
        print("Nao ha raizes reais.")
    elif delta == 0:
        x = -b / (2 * a)
        print(f"Unica raiz real: x = {x}")
    else:
        x1 = (-b + math.sqrt(delta)) / (2 * a)
        x2 = (-b - math.sqrt(delta)) / (2 * a)
        print(f"Raizes reais: x1 = {x1} e x2 = {x2}")
