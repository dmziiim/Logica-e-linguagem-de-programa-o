# Questao 04 - Atualizacao de lista de softwares
softwares = []
for i in range(1, 6):
    softwares.append(input(f"Nome do software {i}: "))

print("Lista original:", softwares)
novo = input("Nome do novo software: ")
softwares.append(novo)

if len(softwares) >= 2:
    removido = softwares.pop(1)  # segunda posicao (indice 1)
    print("Software removido:", removido)

print("Lista apos as alteracoes:", softwares)
