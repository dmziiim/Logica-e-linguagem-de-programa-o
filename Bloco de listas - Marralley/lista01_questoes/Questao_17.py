# Questao 17
tensao = float(input("Tensao da fonte (V): ").replace(",", "."))
resistencia = float(input("Resistencia do circuito (ohms): ").replace(",", "."))

if resistencia == 0:
    print("A resistencia nao pode ser zero.")
else:
    corrente = tensao / resistencia      # I = V / R
    print(f"Corrente eletrica: {corrente:.2f} A")
