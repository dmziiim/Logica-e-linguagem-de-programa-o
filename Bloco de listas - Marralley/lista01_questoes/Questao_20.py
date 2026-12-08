# Questao 20
from datetime import date

nome = input("Nome do participante: ")
ano_nascimento = int(input("Ano de nascimento: "))

ano_atual = date.today().year
idade = ano_atual - ano_nascimento

if idade < 0:
    print("Ano de nascimento invalido.")
elif idade >= 18:
    print(f"{nome}, {idade} anos: pode entrar normalmente na area restrita.")
else:
    print(f"{nome}, {idade} anos: menor de idade, precisa estar acompanhado por um responsavel.")
