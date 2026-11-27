import random #numeros aleatorios
import subprocess
from auxiliar.funcoes import dobro, triplo, quadrado

# def dobro(x):
#     res = x * 2
#     return res

# def triplo(x):
#     res = x * 3
#     return res

# def quadrado(x):
#     res = x ** 2
#     return res

#valor = int(input('informe o numero: '))
subprocess.run('cls', shell=True)
valor = random.randint(10, 100)
valor = random.randint(1, 10)
print(f'Númenro {valor}\nSegundo Número {valor}')

print("""
[2] - Dobro
[3] - Triplo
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
