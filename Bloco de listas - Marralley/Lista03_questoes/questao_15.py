# Questao 15 - Media dos identificadores pares entre 1 e 20
identificadores = list(range(1, 21))
pares_validos = [numero for numero in identificadores if numero % 2 == 0 and 0 < numero < 20]
media = sum(pares_validos) / len(pares_validos)

print("Identificadores que atendem aos criterios:", pares_validos)
print(f"Media dos identificadores: {media:.2f}")
