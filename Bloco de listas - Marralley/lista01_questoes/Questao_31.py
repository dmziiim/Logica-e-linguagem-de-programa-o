# Questao 31
ano = int(input("Digite um ano: "))

if ano % 400 == 0:
    print(f"{ano} e bissexto.")
elif ano % 4 == 0 and ano % 100 != 0:
    print(f"{ano} e bissexto.")
else:
    print(f"{ano} nao e bissexto.")
