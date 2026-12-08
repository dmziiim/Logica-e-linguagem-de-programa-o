# Questao 19 - Exibicao inversa de sete valores de utilizacao da CPU
valores = []
for i in range(1, 8):
    valores.append(int(input(f"Informe o valor inteiro {i}: ")))
print("Valores na ordem inversa:")
for valor in reversed(valores):
    print(valor)
