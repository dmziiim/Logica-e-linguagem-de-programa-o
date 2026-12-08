# Questao 18 - Equipamento mais caro entre cinco cadastrados
equipamentos = []
for i in range(1, 6):
    nome = input(f"Nome do equipamento {i}: ")
    preco = float(input(f"Preco de {nome}: R$ "))
    equipamentos.append((nome, preco))

mais_caro = max(equipamentos, key=lambda item: item[1])
print(f"Equipamento mais caro: {mais_caro[0]} - R$ {mais_caro[1]:.2f}")
