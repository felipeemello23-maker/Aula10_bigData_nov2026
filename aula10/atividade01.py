
def multa(p):
    m = (p - 100) * 4

    return m

LIMITE = 100

pescado = float(input('Informe a quantidade Pescada: '))

if pescado > LIMITE:
    valor_multa = multa(pescado)

    print(f'Peso excedido!\nValor da multa a ser paga R${valor_multa}')

else:
    print('Sem Multa a Ser Paga!')