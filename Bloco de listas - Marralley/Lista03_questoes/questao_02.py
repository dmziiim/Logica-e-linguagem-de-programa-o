# Questao 02 - Calculo condicionado pelo produto
def calcular_resultado(valor1, valor2):
    """Retorna o produto se ele for menor ou igual a 1000; caso contrario, a soma."""
    produto = valor1 * valor2
    if produto <= 1000:
        return produto
    return valor1 + valor2

primeiro = int(input("Informe o primeiro valor inteiro: "))
segundo = int(input("Informe o segundo valor inteiro: "))
print("Resultado:", calcular_resultado(primeiro, segundo))
