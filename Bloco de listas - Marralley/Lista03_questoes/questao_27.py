# Questao 27 - Frequencia de cada letra em um arquivo de texto
from collections import Counter

nome_arquivo = input("Nome do arquivo de texto (.txt): ").strip()
try:
    with open(nome_arquivo, "r", encoding="utf-8") as arquivo:
        texto = arquivo.read().lower()

    # Somente letras sao contadas; espacos, numeros e pontuacao sao ignorados.
    frequencias = Counter(caractere for caractere in texto if caractere.isalpha())

    if not frequencias:
        print("O arquivo nao contem letras.")
    else:
        print("Frequencia das letras:")
        for letra in sorted(frequencias):
            print(f"{letra}: {frequencias[letra]}")
except FileNotFoundError:
    print("Arquivo nao encontrado. Verifique o nome e tente novamente.")
