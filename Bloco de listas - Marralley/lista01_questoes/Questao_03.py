# Questao 03
n = float(input("Digite o valor de n (real positivo): ").replace(",", "."))
x = float(input("Digite o valor de x (real positivo): ").replace(",", "."))

if n > 0 and x > 0:
    resultado = n ** x
    print(f"{n} elevado a {x} = {resultado}")
else:
    print("Os valores de n e x devem ser positivos.")
