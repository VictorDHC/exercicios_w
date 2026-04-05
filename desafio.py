while True:

    numb1 = float(input("Insira o seu número: "))
    op = input("Insira o seu operador (+, -, *, /): ")
    numb2 = float(input("Insira o seu número: "))
    if op == "+":
        print(numb1 + numb2)
    elif op == "-":
        print(numb1 - numb2)
    elif op == "*":
        print(numb1 * numb2)
    elif op == "/":
        if numb2 == 0:
            print("Erro: divisão por zero!")
        else:
            print(numb1 / numb2)
    else:
        print("Operação inválida!")