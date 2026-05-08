print('\nSelecione o código do produto.')

print('''\n
[1] - Sul
[2] - Norte
[3] - Leste
[4] - Oeste
[5 ou 6] - Nordeste
[7 a 9] - Sudeste
[10] - Centro-Oeste
[11] - Nordeste
      ''')

codigo = int(input('Código do produto: '))

match codigo:
    case 1:
        print('Sul')
    case 2:
        print('Norte')
    case 3:
        print('Leste')
    case 4:
        print('Oeste')
    case n if 5 <= n <= 6:
        print('Nordeste')
    case n if 7 <= n <= 9:
        print('Sudeste')
    case 10:
        print('Centro-Oeste')
    case 11:
        print('Nordeste')
    case _:
        print('Importado')
        