# Questao 05
digito = int(input("Digite o ultimo digito da placa (0 a 9): "))

if digito < 0 or digito > 9:
    print("Digito invalido.")
elif digito % 2 == 0:
    print(f"O numero {digito} e par.")
    print("O veiculo deve utilizar o Portao A.")
else:
    print(f"O numero {digito} e impar.")
    print("O veiculo deve utilizar o Portao B.")
