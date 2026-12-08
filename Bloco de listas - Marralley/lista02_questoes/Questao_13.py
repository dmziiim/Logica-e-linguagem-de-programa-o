# Questao 13
disciplina = {
    "nome": "Programacao",
    "professor": "Carlos",
    "carga_horaria": 60,
    "periodo": 1,
}

chave = input("Digite o nome de uma chave: ")

if chave in disciplina:
    print("A chave existe.")
else:
    print("A chave nao foi encontrada.")
