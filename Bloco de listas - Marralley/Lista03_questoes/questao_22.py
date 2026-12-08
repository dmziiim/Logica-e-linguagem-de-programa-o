# Questao 22 - Cadastro de estudante
def cadastrar_estudante():
    """Solicita nome, matricula e curso e confirma o cadastro do estudante."""
    nome = input("Nome do estudante: ")
    matricula = input("Matricula: ")
    curso = input("Curso: ")
    print("\nCadastro realizado com sucesso!")
    print(f"Nome: {nome}")
    print(f"Matricula: {matricula}")
    print(f"Curso: {curso}")

cadastrar_estudante()
