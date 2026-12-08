# Questao 21 - Carga horaria semanal de tres disciplinas
programacao = float(input("Horas de estudo para Programacao: "))
banco_dados = float(input("Horas de estudo para Banco de Dados: "))
redes = float(input("Horas de estudo para Redes de Computadores: "))

if programacao < 0 or banco_dados < 0 or redes < 0:
    print("Valores invalidos. As horas nao podem ser negativas.")
else:
    total = programacao + banco_dados + redes
    print(f"Carga horaria total planejada: {total:g} horas")
