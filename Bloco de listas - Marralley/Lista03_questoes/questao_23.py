# Questao 23 - Comparacao de matriculas em dois cursos e registro em arquivo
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
    arquivo.write(f"Quantidade de alunos do Curso 1: {curso1}\n")
    arquivo.write(f"Quantidade de alunos do Curso 2: {curso2}\n")
    arquivo.write(mensagem + "\n")
print("Resultado salvo em resultado_cursos.txt")
