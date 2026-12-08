# Questao 16
notas = {"Ana": 8.5, "Bruno": 6.0, "Carla": 7.0, "Diego": 4.5}

for nome, nota in notas.items():
    if nota >= 7.0:
        situacao = "Aprovado"
    else:
        situacao = "Reprovado"
    print(f"Estudante: {nome} | Nota: {nota} | Situacao: {situacao}")
