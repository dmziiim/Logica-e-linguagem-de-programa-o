# Questao 23
curso1 = int(input("Quantidade de alunos do Curso 1: "))
curso2 = int(input("Quantidade de alunos do Curso 2: "))

if curso1 > curso2:
    mensagem = "O Curso 1 possui mais alunos."
elif curso2 > curso1:
    mensagem = "O Curso 2 possui mais alunos."
else:
    mensagem = "Os dois cursos possuem a mesma quantidade de alunos."

print(mensagem)

with open("resultado_cursos.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write(f"Curso 1: {curso1}\n")
    arquivo.write(f"Curso 2: {curso2}\n")
    arquivo.write(mensagem + "\n")

print("Dados salvos em resultado_cursos.txt")
