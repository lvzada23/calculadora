def pedir_valores():
    try:
       pass # PEDIR NÚMEROS VALORES AO USUÁRIO
       num1 = float(input("Infomre um valor para ser calculado"))
       num2 = float(input("Infomre mais um valor para ser calculado"))
       return num1, num2
    except ValueError:
       pass #INFORMAR ERRO CASO DIGITE NÚMERO
       print('por favor digite apemas um numero')
       return(pedir_valores)()
def escolher_operacao():
    pass # LÓGICA PARA ESOLHER OPERAÇÃO
    print("\nEscolha a operação:")
    print("1 - Adição (+)")
    print("2 - Subtração (-)")
    print("3 - Multiplicação (*)")
    print("4 - Divisão (/)")
    escolha = input("Digite o número da operação desejada: ")
    return escolha


def calcular():
    pass # FAZER O CALCULO
    num1, num2 = pedir_valores()
    operacao = escolher_operacao()

    if operacao == '1':
        resultado = num1 + num2
        print(f"Resultado: {num1} + {num2} = {resultado}")
    elif operacao == '2':
        resultado = num1 - num2
        print(f"Resultado: {num1} - {num2} = {resultado}")
    elif operacao == '3':
        resultado = num1 * num2
        print(f"Resultado: {num1} * {num2} = {resultado}")
    elif operacao == '4':
        if num2 != 0:
            resultado = num1 / num2
            print(f"Resultado: {num1} / {num2} = {resultado}")
        else:
            print("Erro: divisão por zero não é permitida.")
    else:
        print("Operação inválida. Tente novamente.")
        calcular()

# Executa a calculadora
calcular()