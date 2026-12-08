# Questao 13 - Conversao de temperatura entre Celsius, Fahrenheit e Kelvin
while True:
    print("\n1 - Celsius para Fahrenheit")
    print("2 - Fahrenheit para Celsius")
    print("3 - Celsius para Kelvin")
    print("4 - Kelvin para Celsius")
    print("5 - Fahrenheit para Kelvin")
    print("6 - Kelvin para Fahrenheit")
    opcao = input("Escolha a conversao (1 a 6): ")
    valor = float(input("Informe a temperatura: "))

    if opcao == "1":
        resultado = valor * 9 / 5 + 32
        unidade = "F"
    elif opcao == "2":
        resultado = (valor - 32) * 5 / 9
        unidade = "C"
    elif opcao == "3":
        resultado = valor + 273.15
        unidade = "K"
    elif opcao == "4":
        resultado = valor - 273.15
        unidade = "C"
    elif opcao == "5":
        resultado = (valor - 32) * 5 / 9 + 273.15
        unidade = "K"
    elif opcao == "6":
        resultado = (valor - 273.15) * 9 / 5 + 32
        unidade = "F"
    else:
        print("Opcao invalida.")
        continue

    print(f"Resultado: {resultado:.2f} graus {unidade}")
    continuar = input("Deseja realizar outra conversao? (s/n): ").strip().lower()
    if continuar != "s":
        break
