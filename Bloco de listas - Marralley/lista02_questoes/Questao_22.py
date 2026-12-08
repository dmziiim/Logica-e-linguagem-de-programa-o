# Questao 22
def cadastrar_estudante():
    """Solicita nome, matricula e curso do estudante e confirma o cadastro.

    Parametros: nenhum.
    Retorno: dicionario com as chaves 'nome', 'matricula' e 'curso'.
    """
    nome = input("Nome do estudante: ")
    matricula = input("Matricula: ")
    curso = input("Curso: ")
    print(f"Estudante {nome} (matricula {matricula}, curso {curso}) cadastrado com sucesso!")
    return {"nome": nome, "matricula": matricula, "curso": curso}


cadastrar_estudante()
