# Questao 09
l1 = float(input("Lado L1: ").replace(",", "."))
l2 = float(input("Lado L2: ").replace(",", "."))
l3 = float(input("Lado L3: ").replace(",", "."))

# Condicao de existencia: cada lado menor que a soma dos outros dois
if l1 > 0 and l2 > 0 and l3 > 0 and l1 < l2 + l3 and l2 < l1 + l3 and l3 < l1 + l2:
    print("Os valores formam um triangulo.")
    if l1 == l2 == l3:
        print("O triangulo e equilatero.")
        print("O triangulo nao e escaleno.")
    elif l1 != l2 and l1 != l3 and l2 != l3:
        print("O triangulo nao e equilatero.")
        print("O triangulo e escaleno.")
    else:
        print("O triangulo nao e equilatero.")
        print("O triangulo nao e escaleno (e isosceles).")
else:
    print("Os valores NAO formam um triangulo.")
