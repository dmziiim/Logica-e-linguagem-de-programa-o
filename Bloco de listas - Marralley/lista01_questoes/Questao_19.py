# Questao 19
potencia = float(input("Potencia do aparelho (W): ").replace(",", "."))
tensao = float(input("Tensao de funcionamento (V): ").replace(",", "."))

if tensao == 0:
    print("A tensao nao pode ser zero.")
else:
    corrente = potencia / tensao         # P = V * I  ->  I = P / V
    print(f"Corrente eletrica aproximada: {corrente:.2f} A")
