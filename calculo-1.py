numb = int(input("Insira os números (-1 to exit): "))
soma = 0
contador = 0
while numb != -1:
    soma = soma + numb
    numb = int(input("Insira os números (-1 to exit): "))
    contador = contador + 1
    div1 = soma / contador 
    
print(f"A média é: {div1}")