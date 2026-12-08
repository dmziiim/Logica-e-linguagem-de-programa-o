# Questao 27
caminho = input("Caminho do arquivo .txt: ")

try:
    with open(caminho, "r", encoding="utf-8") as arquivo:
        texto = arquivo.read().lower()
except FileNotFoundError:
    print("Arquivo nao encontrado.")
    texto = ""

contagem = {}
for caractere in texto:
    if "a" <= caractere <= "z":
        if caractere in contagem:
            contagem[caractere] += 1
        else:
            contagem[caractere] = 1

for letra in sorted(contagem):
    print(f"{letra}: {contagem[letra]}")
