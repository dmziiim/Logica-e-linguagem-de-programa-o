# Questao 14
frase = input("Digite uma frase: ").lower()

contagem = {}
for palavra in frase.split():
    if palavra in contagem:
        contagem[palavra] += 1
    else:
        contagem[palavra] = 1

for palavra, qtd in contagem.items():
    print(f"{palavra}: {qtd}")
