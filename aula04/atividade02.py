valor = float(input('\nValor da compra: '))
for_pag = input('Forma de pagmento: ').strip().upper()

if valor > 250 and for_pag == 'PIX':
    desc = valor * 0.16
    valor_final = valor - desc
    print(f'\nTotal da compra: R${valor_final:.2f}')
else:
    print(f'Total da compra: R${valor:.2f}')
    