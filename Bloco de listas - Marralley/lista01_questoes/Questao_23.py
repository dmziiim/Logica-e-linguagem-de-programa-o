# Questao 23
a = float(input("Primeiro valor: ").replace(",", "."))
b = float(input("Segundo valor: ").replace(",", "."))
operacao = input("Operacao (+, -, *, /): ").strip()

if operacao == "+":
    print(f"Resultado: {a} + {b} = {a + b}")
elif operacao == "-":
    print(f"Resultado: {a} - {b} = {a - b}")
elif operacao == "*":
    print(f"Resultado: {a} * {b} = {a * b}")
elif operacao == "/":
    if b == 0:
        print("Erro: divisao por zero.")
    else:
        print(f"Resultado: {a} / {b} = {a / b}")
else:
    print("Operacao invalida.")
