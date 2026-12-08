# Questao 16
tensao = float(input("Tensao (V): ").replace(",", "."))
corrente = float(input("Corrente (A): ").replace(",", "."))

if corrente == 0:
    print("A corrente nao pode ser zero.")
else:
    resistencia = tensao / corrente      # V = R * I  ->  R = V / I
    print(f"Resistencia eletrica: {resistencia:.2f} ohms")
