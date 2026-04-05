
soma = 1
subt = 2
multp = 3
divs = 4
voltar = 0

while True:
    calc = float(input("Bem-vindo! Soma = 1, Subtração = 2, Multiplicação = 3, Divisão = 4, Sair = 0: "))
    if calc == soma:
        while True:
            calc1 = float(input("Escolha o número (0 para sair): "))
            if calc1 == 0:
                break
            else:
                somacontador = 0
                while somacontador < 1:
                    somaop = 0
                    calc2 = float(input("Escolha o número: "))
                    somaop = calc1 + calc2
                    somacontador = somacontador + 1
                print("Seu resultado é", somaop)
    elif calc == subt:
        while True:
            calcsubt = float(input("Escolha o número (0 para sair): "))
            if calcsubt == 0:
                break
            else:
                subtcontador = 0
                while subtcontador < 1:
                    subtop = 0
                    calcsubt2 = float(input("Escolha o número: "))
                    subtop = calcsubt - calcsubt2
                    subtcontador = subtcontador + 1
                print("Seu resultado é: ", subtop)
    elif calc == multp:
        while True:
            calcmultp = float(input("Escolha o número (0 para sair): "))
            if calcmultp == 0:
                break        
            else:
                multpcontador = 0
                while multpcontador < 1:
                    multp = 0
                    calcmultp2 = float(input("Escolha o número: "))
                    multp = calcmultp * calcmultp2
                    multpcontador = multpcontador + 1
                print("Seu resultado é: ", multp)
    elif calc == divs:
        while True:
            calcdivis = float(input("Escolha o número (0 para sair): "))
            if calcdivis == 0:
                break        
            else:
                divcontador = 0
                while divcontador < 1:
                    divop = 0
                    calcdiv2 = float(input("Escolha o número: "))
                    divop = calcdivis / calcdiv2
                    divcontador = divcontador + 1
                print("Seu resultado é: ", divop)
    elif calc >= 5 or calc < 0:
        print("Entrada Incorreta")

    else:
        break

