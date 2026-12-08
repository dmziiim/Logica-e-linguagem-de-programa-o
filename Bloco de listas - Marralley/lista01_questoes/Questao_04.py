# Questao 04
import math

print("1 - Calcular a hipotenusa")
print("2 - Calcular um cateto")
opcao = input("Escolha uma opcao: ").strip()

if opcao == "1":
    a = float(input("Valor do primeiro cateto: ").replace(",", "."))
    b = float(input("Valor do segundo cateto: ").replace(",", "."))
    hipotenusa = math.sqrt(a ** 2 + b ** 2)
    print(f"Hipotenusa: {hipotenusa:.2f}")
elif opcao == "2":
    h = float(input("Valor da hipotenusa: ").replace(",", "."))
    c = float(input("Valor do outro cateto: ").replace(",", "."))
    if h > c:
        cateto = math.sqrt(h ** 2 - c ** 2)
        print(f"Cateto: {cateto:.2f}")
    else:
        print("A hipotenusa deve ser maior que o cateto.")
else:
    print("Opcao invalida.")
