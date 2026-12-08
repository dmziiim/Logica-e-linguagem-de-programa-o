# Questao 07
notas = []
while True:
    valor = input("Digite uma nota (ENTER para encerrar): ")
    if valor == "":
        break
    try:
        notas.append(float(valor.replace(",", ".")))
    except ValueError:
        print("Entrada invalida.")

try:
    media = sum(notas) / len(notas)
    print(f"Media: {media:.2f}")
except ZeroDivisionError:
    print("Erro: a lista esta vazia, nao e possivel calcular a media.")
