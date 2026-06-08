def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    return a / b

def potencia(a, b):
    return a ** b

def calcular_media(lista):
    if len(lista) == 0:
        raise ValueError("Lista vazia")

    return sum(lista) / len(lista)