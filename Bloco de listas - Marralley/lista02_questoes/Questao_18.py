# Questao 18
inventario = {
    "PAT-001": {"Equipamento": "Computador", "Marca": "Dell", "Situacao": "Funcionando"},
    "PAT-002": {"Equipamento": "Monitor", "Marca": "LG", "Situacao": "Em manutencao"},
    "PAT-003": {"Equipamento": "Roteador", "Marca": "TP-Link", "Situacao": "Funcionando"},
}

for patrimonio, info in inventario.items():
    print(f"Patrimonio: {patrimonio}")
    for campo, valor in info.items():
        print(f"  {campo}: {valor}")
    print()
