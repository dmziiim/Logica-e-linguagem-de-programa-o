# Questao 29
frequencia = float(input("Frequencia (%): ").replace(",", "."))
media = float(input("Media do estudante: ").replace(",", "."))

if frequencia >= 75 and media >= 7.0:
    print("Acesso autorizado.")
else:
    print("Acesso negado.")
