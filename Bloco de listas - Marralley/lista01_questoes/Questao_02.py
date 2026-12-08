# Questao 02
VELOCIDADE_KM_S = 30   # velocidade media da Terra em km/s

horas = float(input("Tempo de deslocamento da Terra (em horas): ").replace(",", "."))

segundos = horas * 3600
distancia_km = VELOCIDADE_KM_S * segundos
distancia_m = distancia_km * 1000

print(f"Distancia percorrida: {distancia_m:.2f} metros")
