# Questao 06 - Valores inteiros entre dois codigos
valor1 = int(input("Informe o primeiro codigo inteiro: "))
valor2 = int(input("Informe o segundo codigo inteiro: "))

inicio = min(valor1, valor2)
fim = max(valor1, valor2)
print("Valores no intervalo:")
for numero in range(inicio, fim + 1):
    print(numero)
