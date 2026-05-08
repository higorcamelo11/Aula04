tempo = float(input('Informe seu tepo de casa: '))
setor = input('Informe seu setor :').upper()
salario = float(input('Informe seu salário: '))

if setor == 'A' and tempo >= 3: #and - or #
    print('18%')
    aumento = salario * 0.18
    novo_salario = salario + aumento
else:
    print('9%')
    aumento = salario * 0.09
    novo_salario = salario + aumento
    
    
print(f'\nAumento: {aumento:.2f}')
print(f'Novo salário: {novo_salario:.2f}')