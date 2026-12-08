# Questao 30
nota = float(input("Nota final (0 a 10): ").replace(",", "."))

if nota < 0 or nota > 10:
    print("Nota invalida.")
elif nota >= 7.0:
    print("Aprovado")
elif nota >= 5.0:
    print("Recuperacao")
else:
    print("Reprovado")
