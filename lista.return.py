#questao 1
def soma(a, b):
     adicao = a + b
     return adicao
print(soma(5, 10))
#questao 2
def quadrado(x):
    multiplicacao  = x * x
    return multiplicacao
#questao 3
def maior(a, b):
    if a > b:
        return a
    else:
        return b
#questao 4
def par(n):
    if (n % 2 == 0):
        return True
    else:
        return False
#questao 5
def media(a,b,c):
    resultado = (a + b + c)/3
    return resultado
#questao 6
def area_retangulo(l,h):
    resultado = l * h
    return resultado
#questao 7
def cumprimento(nome):
    frase = "Olá" + nome  +"!"
    return frase
#questao 8
def dobro(n):
    resultado = n * 2
    return resultado
#questao 9
def resto_divisao(a, b):
    resultado = a % b
    return resultado
print(resto_divisao(7,2))
    
