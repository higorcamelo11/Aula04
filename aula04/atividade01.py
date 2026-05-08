salario = float(input('\nSeu salário: R$ '))
total_venda = float(input('Vendas: R$ '))

if total_venda > 1000:
    bonus = 100
    salario_total = salario + bonus
    print(f'\nSeu salário é: R$ {salario:.2f}')
    print(f'Seu bônus é: R$ {bonus:.2f}')
    print(f'Seu salário atualizado é: R$ {salario_total:.2f}')
else:
    bonus = 20
    salario_total = salario + bonus
    print(f'\nSeu salário é: R$ {salario:.2f}')
    print(f'Seu bônus é: R$ {bonus:.2f}')
    print(f'Seu salário atualizado é: R$ {salario_total:.2f}')
