# Questao 26
idade = int(input("Digite a idade: "))

if idade < 0:
    print("Idade invalida.")
elif idade <= 12:
    print("Crianca")
elif idade <= 18:
    print("Adolescente")
else:
    print("Adulto")
