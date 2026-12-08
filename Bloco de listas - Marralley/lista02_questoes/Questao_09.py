# Questao 09
notas = []
while len(notas) < 5:
    try:
        nota = float(input(f"Digite a nota {len(notas) + 1}: ").replace(",", "."))
        notas.append(nota)
    except ValueError:
        print("Entrada invalida: digite um numero, nao um texto.")

print("Notas:", notas)
print("Media:", sum(notas) / len(notas))
print("Maior nota:", max(notas))
print("Menor nota:", min(notas))
