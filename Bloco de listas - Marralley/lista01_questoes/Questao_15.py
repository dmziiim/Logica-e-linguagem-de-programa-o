# Questao 15
nota1 = float(input("Nota da primeira avaliacao (peso 4): ").replace(",", "."))
nota2 = float(input("Nota da segunda avaliacao (peso 6): ").replace(",", "."))

media = (nota1 * 4 + nota2 * 6) / (4 + 6)

print(f"Media final: {media:.2f}")
