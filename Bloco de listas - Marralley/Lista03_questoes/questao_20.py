# Questao 20 - Soma de cinco medicoes de memoria
medicoes = []
for i in range(1, 6):
    medicoes.append(float(input(f"Informe a medicao {i}: ")))
print("Soma de todas as medicoes:", sum(medicoes))
