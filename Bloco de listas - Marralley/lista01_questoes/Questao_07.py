# Questao 07
arquivos = 5776
grupo = 3

if arquivos % grupo == 0:
    print(f"E possivel formar {arquivos // grupo} grupos de {grupo} arquivos, sem sobras.")
else:
    print(f"Nao e possivel distribuir igualmente: sobrariam {arquivos % grupo} arquivo(s).")
