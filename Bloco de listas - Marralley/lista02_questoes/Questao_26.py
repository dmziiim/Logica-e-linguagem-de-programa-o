# Questao 26
def calcular_comissao(valor_servico):
    """Calcula e exibe a comissao de 10% do valor do servico.

    Parametros: valor_servico (float) - valor do servico realizado.
    Retorno: valor da comissao (float).
    """
    comissao = valor_servico * 0.10
    print(f"Comissao do tecnico: R$ {comissao:.2f}")
    return comissao


valor = float(input("Valor do servico: R$ "))
calcular_comissao(valor)
