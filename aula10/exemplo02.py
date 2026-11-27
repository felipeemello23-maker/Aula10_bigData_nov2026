def dobro(x):
    res = x * 2
    return res

def triplo(x):
    res = x * 3
    return res

def quadrado(x):
    res = x ** 2
    return res

valor = int(input('informe o numero: '))

print("""
[2] - Dobro
[3]- Triplo
[4] - Quadrado
""")

opcao = int(input('informe a Opção: '))

match opcao:

    case 2:
        resultado = dobro(valor)

    case 3:
        resultado = triplo(valor)

    case 4:
        resultado = quadrado(valor)

    case _:
        resultado = 'Opção invalida'


print(f'O resultado é {resultado}')
