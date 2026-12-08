# Questao 07 - Sequencia numerica repetindo cada numero
limite = int(input("Informe um numero inteiro positivo: "))
if limite < 1:
    print("Informe um numero maior que zero.")
else:
    for numero in range(1, limite + 1):
        print(str(numero) * numero)
