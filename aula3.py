saldo: float = 2000

while True:
    menu = int(input('Digite 1 para débito \n 2 para depósito \n 3 para saldo \n 0 para encerrar \n'))
    if menu == 0:
        print('O sistema está sendo encerrado')
        break
    elif menu == 1:
        valorDebitado = float(input('Digite o valor a ser debitado'))
        if valorDebitado < 0:
            print('Valor inválido')
        elif valorDebitado > saldo:
            print('Saldo insuficiente')
        else:
            saldo -= valorDebitado
            print (f'Seu saldo atual é {saldo}')
    elif menu == 2:
        valorDepositado = float(input('Digite o valor a ser depositado'))
        if valorDepositado <= 0:
            print ('Valor inválido')
        else:
            saldo += valorDepositado
            print (f'Seu saldo atual é')
    elif menu == 3:
        print (f'Seu saldo atual é {saldo}')
    else:
        print('Opção inválida')

