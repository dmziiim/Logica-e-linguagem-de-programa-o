# Questao 26 - Comissao de 10% por servico realizado
def calcular_comissao(valor_servico):
    """Calcula e retorna 10 por cento do valor de um servico."""
    return valor_servico * 0.10

valor = float(input("Informe o valor do servico realizado: R$ "))
if valor < 0:
    print("Valor invalido. Informe um valor nao negativo.")
else:
    comissao = calcular_comissao(valor)
    print(f"Comissao devida: R$ {comissao:.2f}")
