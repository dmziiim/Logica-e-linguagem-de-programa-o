# Questao 08
notas = [7.5, 6.0, 8.0, 9.5, 5.5, 7.0, 4.0, 10.0, 6.5, 7.2]

aprovados = 0
for nota in notas:
    if nota >= 7.0:
        aprovados += 1

print(f"{aprovados} estudantes foram aprovados.")
