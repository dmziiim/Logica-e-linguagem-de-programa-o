# Questao 11
valor = float(input("Valor emprestado: R$ ").replace(",", "."))
taxa = float(input("Taxa de juros mensal (%): ").replace(",", "."))
meses = int(input("Quantidade de meses: "))

juros = valor * (taxa / 100) * meses
montante = valor + juros

print(f"Juros pagos ao final do periodo: R$ {juros:.2f}")
print(f"Montante total a ser pago: R$ {montante:.2f}")
