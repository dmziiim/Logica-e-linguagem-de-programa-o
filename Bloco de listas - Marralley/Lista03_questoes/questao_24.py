# Questao 24 - Organizacao da lista de convidados
convidados = []
for i in range(1, 6):
    convidados.append(input(f"Nome do convidado {i}: "))

print("\nConvites iniciais:")
for nome in convidados:
    print(f"{nome}, voce esta convidado(a) para o jantar!")

indisponivel = input("\nQuem nao podera comparecer? ")
if indisponivel in convidados:
    indice = convidados.index(indisponivel)
    substituto = input("Nome da pessoa substituta: ")
    convidados[indice] = substituto
else:
    print("Nome nao encontrado; a lista sera mantida.")

print("\nConvites atualizados:")
for nome in convidados:
    print(f"{nome}, voce esta convidado(a) para o jantar!")

print("\nAdicione tres convidados:")
novo_inicio = input("Convidado para o inicio: ")
convidados.insert(0, novo_inicio)
novo_meio = input("Convidado para o meio: ")
convidados.insert(len(convidados) // 2, novo_meio)
novo_final = input("Convidado para o final: ")
convidados.append(novo_final)

# Como ha apenas duas vagas, o convidado adicionado ao final e removido.
removido = convidados.pop()
print(f"{removido}, infelizmente voce nao podera participar.")

print("\nConvites confirmados para os dois novos convidados restantes:")
print(f"{novo_inicio}: convite confirmado!")
print(f"{novo_meio}: convite confirmado!")

convidados.clear()
print("Lista final de convidados:", convidados)
