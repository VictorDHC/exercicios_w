while True:
    nota = int(input("informe a nota: "))
    if nota < 0 or nota > 10:
        print("Nota Inválida")
    else:
        print("Nota Válida")
        break
