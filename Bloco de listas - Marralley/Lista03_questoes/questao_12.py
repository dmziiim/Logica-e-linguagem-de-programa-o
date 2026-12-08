# Questao 12 - Soma de codigos divisiveis por 3
codigos = []
for i in range(1, 11):
    codigos.append(int(input(f"Informe o codigo numerico {i}: ")))

soma = sum(codigo for codigo in codigos if codigo % 3 == 0)
print("Soma dos codigos divisiveis por 3:", soma)
