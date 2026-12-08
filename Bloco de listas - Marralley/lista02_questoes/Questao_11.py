# Questao 11
estudante = {
    "Nome": "Maria Silva",
    "Matricula": "20230001",
    "Idade": 20,
    "Curso": "Licenciatura em Ciencia da Computacao",
    "Semestre": 3,
}

estudante["Semestre"] = 4                                   # atualiza o semestre
estudante["E-mail institucional"] = "maria@ifbaiano.edu.br"  # adiciona o e-mail
del estudante["Idade"]                                      # remove a idade

print(estudante)
