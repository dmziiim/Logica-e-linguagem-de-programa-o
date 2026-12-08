# Questao 10 - Menor latencia entre dez testes
latencias = []
for i in range(1, 11):
    latencias.append(float(input(f"Informe a latencia do teste {i} (ms): ")))
print(f"Menor latencia registrada: {min(latencias):.2f} ms")
