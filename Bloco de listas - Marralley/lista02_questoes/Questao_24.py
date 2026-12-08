# Questao 24
convidados = ["Ana", "Bruno", "Carla", "Diego", "Elisa"]

for nome in convidados:
    print(f"Ola, {nome}! Voce esta convidado(a) para o jantar.")

# Um convidado nao podera comparecer: substituir por outra pessoa
print(f"\n{convidados[2]} nao podera comparecer.")
convidados[2] = "Fernanda"
for nome in convidados:
    print(f"Ola, {nome}! Voce esta convidado(a) para o jantar.")

# Mesa maior: uma pessoa no inicio, uma no meio e uma no final
convidados.insert(0, "Gustavo")
convidados.insert(len(convidados) // 2, "Helena")
convidados.append("Igor")
print("\nMesa maior! Nova lista:", convidados)
for nome in convidados:
    print(f"Ola, {nome}! Voce esta convidado(a) para o jantar.")

# A mesa maior nao chegou: so cabem duas pessoas
print()
while len(convidados) > 2:
    removido = convidados.pop()
    print(f"{removido}, infelizmente voce nao podera participar do jantar.")

# Confirma as duas restantes e esvazia a lista
print("\nConvite confirmado para:", convidados)
while len(convidados) > 0:
    convidados.pop()
print("Lista final:", convidados)
