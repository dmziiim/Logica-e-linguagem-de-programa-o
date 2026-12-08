# Questao 21
prog = float(input("Horas de estudo para Programacao: "))
bd = float(input("Horas de estudo para Banco de Dados: "))
redes = float(input("Horas de estudo para Redes de Computadores: "))

if prog < 0 or bd < 0 or redes < 0:
    print("Valores invalidos: as horas nao podem ser negativas.")
else:
    total = prog + bd + redes
    print(f"Carga horaria total planejada: {total} horas")
