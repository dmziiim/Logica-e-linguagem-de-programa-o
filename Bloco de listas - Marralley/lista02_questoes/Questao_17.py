# Questao 17
agenda = {}

for i in range(3):
    nome = input(f"Nome do contato {i + 1}: ")
    telefone = input("Telefone: ")
    agenda[nome] = telefone

busca = input("Digite o nome para buscar: ")

if busca in agenda:
    print(f"Telefone: {agenda[busca]}")
else:
    print("Contato nao encontrado")
