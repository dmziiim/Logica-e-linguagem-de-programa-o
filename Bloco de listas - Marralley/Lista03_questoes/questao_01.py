# Questao 01 - Ciclos de requisicoes
for ciclo in range(10):
    anterior = ciclo - 1 if ciclo > 0 else 0
    print(f"Ciclo atual: {ciclo}")
    print(f"Ciclo anterior: {anterior}")
    print(f"Soma: {ciclo + anterior}\n")
