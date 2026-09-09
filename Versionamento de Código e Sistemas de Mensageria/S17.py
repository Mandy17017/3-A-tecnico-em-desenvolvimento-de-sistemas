def calcular_total(valor, taxa):
    if valor < 0:
        return 0
 
    total = valor + (valor * taxa)
    print("Total calculado:", total)
    return total
 
 
calcular_total(100, 0.1)
calcular_total(-50, 0.1)

print("Fim do programa")
