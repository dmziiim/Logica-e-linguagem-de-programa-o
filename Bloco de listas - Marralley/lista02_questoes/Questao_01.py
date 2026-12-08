# Questao 01
numeros = []
while len(numeros) < 10:
    try:
        n = int(input(f"Digite o {len(numeros) + 1}o numero divisivel por 6: "))
    except ValueError:
        print("Digite um numero inteiro.")
        continue
    if n % 6 == 0:
        numeros.append(n)
    else:
        print(f"{n} nao e divisivel por 6. Tente novamente.")

print("Numeros:", numeros)
print("Soma:", sum(numeros))
