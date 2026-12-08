# Questao 10
valor = float(input("Valor financiado: R$ ").replace(",", "."))
taxa = float(input("Taxa de juros mensal (%): ").replace(",", "."))
meses = int(input("Quantidade de meses: "))

juros = valor * (taxa / 100) * meses     # juros simples: J = C * i * t
montante = valor + juros

print(f"Juros acumulados: R$ {juros:.2f}")
print(f"Montante total a ser pago: R$ {montante:.2f}")
