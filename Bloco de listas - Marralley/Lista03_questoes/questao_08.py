# Questao 08 - Tabuada de um numero inteiro de 1 a 10
numero = int(input("Informe um numero inteiro entre 1 e 10: "))
if 1 <= numero <= 10:
    for multiplicador in range(1, 11):
        print(f"{numero} x {multiplicador} = {numero * multiplicador}")
else:
    print("Numero invalido. Informe um valor de 1 a 10.")
