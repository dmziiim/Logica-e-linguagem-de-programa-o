# Questao 18
tensao = float(input("Tensao de funcionamento (V): ").replace(",", "."))
corrente = float(input("Corrente consumida (A): ").replace(",", "."))

potencia = tensao * corrente             # P = V * I

print(f"Potencia do equipamento: {potencia:.2f} W")
