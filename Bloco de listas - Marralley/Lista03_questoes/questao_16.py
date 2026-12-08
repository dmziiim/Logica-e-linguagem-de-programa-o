# Questao 16 - Quantidade de codigos multiplos de 7 no intervalo
limite_inferior = int(input("Informe o limite inferior: "))
limite_superior = int(input("Informe o limite superior: "))
inicio = min(limite_inferior, limite_superior)
fim = max(limite_inferior, limite_superior)
quantidade = sum(1 for codigo in range(inicio, fim + 1) if codigo % 7 == 0)
print("Quantidade de codigos multiplos de 7:", quantidade)
