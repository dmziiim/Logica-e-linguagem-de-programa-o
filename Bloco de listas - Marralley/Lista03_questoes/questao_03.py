# Questao 03 - Analise de 10 testes de latencia
latencias = []
for i in range(1, 11):
    valor = float(input(f"Latencia do teste {i} (ms): "))
    latencias.append(valor)

menor_ou_igual_100 = sum(valor <= 100 for valor in latencias)
maior_100 = sum(valor > 100 for valor in latencias)
media = sum(latencias) / len(latencias)
maior_latencia = max(latencias)

print("Testes com latencia menor ou igual a 100 ms:", menor_ou_igual_100)
print("Testes com latencia superior a 100 ms:", maior_100)
print(f"Media das latencias: {media:.2f} ms")
print(f"Maior latencia: {maior_latencia:.2f} ms")
