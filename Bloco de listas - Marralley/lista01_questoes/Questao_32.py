# Questao 32
peso = float(input("Peso (kg): ").replace(",", "."))
altura = float(input("Altura (m): ").replace(",", "."))

if peso <= 0 or altura <= 0:
    print("Peso e altura devem ser maiores que zero.")
else:
    imc = peso / (altura ** 2)
    print(f"IMC: {imc:.2f}")
    if imc < 18.5:
        print("Classificacao: Abaixo do peso")
    elif imc < 25:
        print("Classificacao: Peso normal")
    elif imc < 30:
        print("Classificacao: Sobrepeso")
    else:
        print("Classificacao: Obesidade")
