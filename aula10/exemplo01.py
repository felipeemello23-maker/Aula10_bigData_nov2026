
def calcula_bonus(v, s):
    b =  v * 0.10
    s = s + b
    return b, s
 

# aqui para baixo o código inicia
META = 12000

venda = float(input('informe o valor que o vendedor fez: '))
salario = float(input('informe o salário: '))

if venda >= META:
    #função chamada p/ bonus de 10%
    bonus, novo_salario = calcula_bonus(venda, salario)

    print(F' valor do Bônus R$ {bonus} ' )
    print(F' Salário com Bônus R$ {novo_salario} ' )

else:
    print('sem Bônus')
    print(f'Salário: R$ {salario}')

