# Questao 25 - Analise de dez tempos de resposta
# Os tempos sao armazenados em ordem crescente.
tempos = []
for i in range(1, 11):
    tempos.append(float(input(f"Tempo de resposta do teste {i} (ms): ")))
tempos.sort()

menor_ou_igual_100 = sum(tempo <= 100 for tempo in tempos)
maior_100 = sum(tempo > 100 for tempo in tempos)
media = sum(tempos) / len(tempos)
maior_tempo = max(tempos)

print("Tempos em ordem crescente:", tempos)
print("Quantidade com latencia menor ou igual a 100 ms:", menor_ou_igual_100)
print("Quantidade com latencia superior a 100 ms:", maior_100)
print(f"Media das latencias: {media:.2f} ms")
print(f"Maior latencia registrada: {maior_tempo:.2f} ms")
