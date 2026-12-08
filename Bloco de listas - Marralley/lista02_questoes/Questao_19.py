# Questao 19
alunos = {
    "Joao": {"Nota 1": 8.0, "Nota 2": 7.5, "Media": 0},
    "Maria": {"Nota 1": 5.0, "Nota 2": 6.0, "Media": 0},
}

for nome, dados in alunos.items():
    dados["Media"] = (dados["Nota 1"] + dados["Nota 2"]) / 2

    print(f"Aluno: {nome}")
    print(f"Nota 1: {dados['Nota 1']}")
    print(f"Nota 2: {dados['Nota 2']}")
    print(f"Media: {dados['Media']}")
    if dados["Media"] >= 7.0:
        print("Situacao: Aprovado")
    else:
        print("Situacao: Reprovado")
    print()
