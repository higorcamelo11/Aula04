print('''
[1] - Marketing
[2] - Financeiro
[3 a 5] - ADM
[6 a 9] - TI
[10 a 20] - Serviços Gerais
''')

codigo = int(input('Escolha uma opção: '))

match codigo:
    case 1:
        print('\nMarketing')
    case 2:
        print('\nFinanceiro')
    case 3 | 4 | 5:
        print('\nADM')
    case numero if 6 <= numero <= 9:
        print('TI')
    case n if 10 <= n <= 20:
        print('Serviços Gerais')
    case _:
        print('\nOpção Inválida.')

print('\nPrograma encerrado!')
