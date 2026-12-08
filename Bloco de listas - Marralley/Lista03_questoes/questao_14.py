# Questao 14 - Fatorial de um numero inteiro nao negativo
numero = int(input("Informe um numero inteiro nao negativo: "))
if numero < 0:
    print("Numero invalido. O fatorial nao esta definido para negativos.")
else:
    fatorial = 1
    for valor in range(1, numero + 1):
        fatorial *= valor
    print(f"Fatorial de {numero}: {fatorial}")
