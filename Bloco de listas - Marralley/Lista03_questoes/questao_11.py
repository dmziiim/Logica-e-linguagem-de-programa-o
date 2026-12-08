# Questao 11 - Maior utilizacao do processador em 15 periodos
utilizacoes = []
for i in range(1, 16):
    utilizacoes.append(float(input(f"Utilizacao do processador no periodo {i}: ")))
print("Maior valor observado:", max(utilizacoes))
