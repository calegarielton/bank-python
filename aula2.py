

saldo: float = 2000

valorDebitado = float(input('Digite um valor a ser debitado'))

if valorDebitado <= 0:
    print('Valor inválido')
elif valorDebitado > saldo:
    print('Saldo insuficiente')
else:
    saldo -= valorDebitado
    print(f'Então seu saldo é {saldo:.2f}')