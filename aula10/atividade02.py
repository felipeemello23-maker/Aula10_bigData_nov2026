#importando Bibliotecas 
import random #numeros aleatorios
import subprocess #processos

def multiplicação(v1, v2):
    res = valor1 * valor2
    return res

def subtração(v1, v2):
    res = valor1 - valor2
    return res

def soma(v1, v2):
    res = valor1 + valor2
    return res

def divisão(v1, v2):
    res = valor1 + valor2
    return res

# valor1 = float(input('informe o primeiro numero: '))
# valor2 = float(input('informe o segundo numero: '))

subprocess.run('cls', shell=True)
valor1 = random.randint(10, 100)
valor2 = random.randint(1, 10)
print(f'Númenro {valor1}\n e número {valor2}')

print("""
[1] - multiplicação
[2] - subtração
[3] - soma
[4] - divisão
""")

opcao = int(input('informe a Opção: '))

match opcao:

    case 1:
        resultado = multiplicação(valor1, valor2)

    case 2:
        resultado = subtração(valor1, valor2)

    case 3:
        resultado = soma(valor1, valor2)

    case 4:
        resultado = divisão(valor1, valor2)

    case _:
        resultado = 'Opção invalida'


print(f'O resultado é {resultado}')