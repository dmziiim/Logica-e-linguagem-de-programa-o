# Questao 14
preco = float(input("Preco unitario: R$ ").replace(",", "."))
quantidade = int(input("Quantidade: "))
desconto = float(input("Desconto em reais: R$ ").replace(",", "."))

total = preco * quantidade - desconto

print(f"Total a pagar: R$ {total:.2f}")
