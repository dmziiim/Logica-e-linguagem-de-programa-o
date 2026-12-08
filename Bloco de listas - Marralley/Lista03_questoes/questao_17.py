# Questao 17 - Contagem de vogais e consoantes em dez letras
vogais = "aeiou"
quantidade_vogais = 0
quantidade_consoantes = 0

for i in range(1, 11):
    letra = input(f"Informe a letra {i}: ").strip()
    while len(letra) != 1 or not letra.isalpha():
        letra = input("Digite apenas uma letra: ").strip()
    letra = letra.lower()
    if letra in vogais:
        quantidade_vogais += 1
    else:
        quantidade_consoantes += 1

print("Quantidade de vogais:", quantidade_vogais)
print("Quantidade de consoantes:", quantidade_consoantes)
