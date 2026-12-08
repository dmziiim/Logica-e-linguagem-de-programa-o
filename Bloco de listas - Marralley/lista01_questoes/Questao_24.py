# Questao 24
soma = 0
validas = 0

for i in range(1, 6):
    medicao = float(input(f"Medicao {i}: ").replace(",", "."))
    # Valida: maior que 0 e menor que 1000
    if medicao > 0 and medicao < 1000:
        soma += medicao
        validas += 1

if validas == 0:
    print("Nenhuma medicao valida foi registrada. Nao e possivel calcular a media.")
else:
    print(f"Medicoes validas: {validas}")
    print(f"Media das medicoes validas: {soma / validas:.2f}")
