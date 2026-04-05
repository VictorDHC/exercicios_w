contador = 1
pares = 0
impares = 0

while contador <= 10:
    numb = int(input("insira os números: "))
    if numb % 2 == 0:
        pares = pares + 1
    else:
        impares = impares + 1

    contador = contador + 1
print("pares:", pares)
print("impares:", impares)