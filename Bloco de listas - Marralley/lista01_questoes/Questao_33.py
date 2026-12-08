# Questao 33
t1 = float(input("Tempo do servidor 1 (ms): ").replace(",", "."))
t2 = float(input("Tempo do servidor 2 (ms): ").replace(",", "."))
t3 = float(input("Tempo do servidor 3 (ms): ").replace(",", "."))
t4 = float(input("Tempo do servidor 4 (ms): ").replace(",", "."))

menor = min(t1, t2, t3, t4)

print(f"Menor tempo de resposta: {menor} ms")
