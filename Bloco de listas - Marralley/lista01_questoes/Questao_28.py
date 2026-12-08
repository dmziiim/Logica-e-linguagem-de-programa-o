# Questao 28
x = float(input("Coordenada x: ").replace(",", "."))
y = float(input("Coordenada y: ").replace(",", "."))

if x > 0 and y > 0:
    print("O ponto esta no Primeiro Quadrante.")
elif x < 0 and y > 0:
    print("O ponto esta no Segundo Quadrante.")
elif x < 0 and y < 0:
    print("O ponto esta no Terceiro Quadrante.")
elif x > 0 and y < 0:
    print("O ponto esta no Quarto Quadrante.")
else:
    print("O ponto esta em um dos eixos ou na origem.")
