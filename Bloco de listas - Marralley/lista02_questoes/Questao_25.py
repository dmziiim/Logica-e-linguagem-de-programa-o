# Questao 25
def filtrar_tempos(tempos, limite_inferior, limite_superior):
    """Identifica e exibe os tempos de resposta dentro do intervalo.

    Parametros:
        tempos: lista ordenada de tempos de resposta (ms).
        limite_inferior: menor tempo aceito (inclusive).
        limite_superior: maior tempo aceito (inclusive).
    Retorno: sublista com os tempos entre os limites.
    """
    sublista = []
    for tempo in tempos:
        if limite_inferior <= tempo <= limite_superior:
            sublista.append(tempo)
    print(sublista)
    return sublista


tempos = [15, 22, 35, 48, 60, 75, 90, 120]
limite_inferior = 35
limite_superior = 75

filtrar_tempos(tempos, limite_inferior, limite_superior)  # [35, 48, 60, 75]
