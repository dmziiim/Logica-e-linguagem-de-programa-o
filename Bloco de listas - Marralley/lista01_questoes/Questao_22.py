# Questao 22
nota1 = float(input("Primeira nota: ").replace(",", "."))
nota2 = float(input("Segunda nota: ").replace(",", "."))

media = (nota1 + nota2) / 2

print(f"Media final: {media:.2f}")
if media >= 6.0:
    print("Situacao: Aprovado")
else:
    print("Situacao: Reprovado")
