class Nodo:
    def __init__(self, valor, izq=None, der=None):
        self.valor = valor
        self.izq = izq
        self.der = der


def evaluar(n):
    if n.valor == '+':
        return evaluar(n.izq) + evaluar(n.der)
    if n.valor == '*':
        return evaluar(n.izq) * evaluar(n.der)
    return valores[n.valor]


valores = {'a': 2, 'b': 3, 'c': 4, 'd': 5}

arbol = Nodo('+',
             Nodo('*', Nodo('a'), Nodo('b')),
             Nodo('+', Nodo('c'), Nodo('d')))

print("Resultado:", evaluar(arbol))


def inorden(n):
    if n is not None:
        inorden(n.izq)
        print(n.valor, end=" ")
        inorden(n.der)


def preorden(n):
    if n is not None:
        print(n.valor, end=" ")
        preorden(n.izq)
        preorden(n.der)


def postorden(n):
    if n is not None:
        postorden(n.izq)
        postorden(n.der)
        print(n.valor, end=" ")


print("Inorden:")
inorden(arbol)
print("\nPreorden:")
preorden(arbol)
print("\nPostorden:")
postorden(arbol)