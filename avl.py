# avl.py

class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izq = None
        self.der = None
        self.altura = 1


def altura(nodo):
    if not nodo:
        return 0
    return nodo.altura

def balance(nodo):
    if not nodo:
        return 0
    return altura(nodo.izq) - altura(nodo.der)


def rotar_derecha(y):
    x = y.izq
    T2 = x.der

    x.der = y
    y.izq = T2

    y.altura = 1 + max(altura(y.izq), altura(y.der))
    x.altura = 1 + max(altura(x.izq), altura(x.der))

    return x

def rotar_izquierda(x):
    y = x.der
    T2 = y.izq

    y.izq = x
    x.der = T2

    x.altura = 1 + max(altura(x.izq), altura(x.der))
    y.altura = 1 + max(altura(y.izq), altura(y.der))

    return y


def insertar(raiz, valor):
    if not raiz:
        return Nodo(valor)

    if valor < raiz.valor:
        raiz.izq = insertar(raiz.izq, valor)
    else:
        raiz.der = insertar(raiz.der, valor)

    raiz.altura = 1 + max(altura(raiz.izq), altura(raiz.der))
    fb = balance(raiz)

    if fb > 1 and valor < raiz.izq.valor:
        return rotar_derecha(raiz)

    if fb < -1 and valor > raiz.der.valor:
        return rotar_izquierda(raiz)

    if fb > 1 and valor > raiz.izq.valor:
        raiz.izq = rotar_izquierda(raiz.izq)
        return rotar_derecha(raiz)

    if fb < -1 and valor < raiz.der.valor:
        raiz.der = rotar_derecha(raiz.der)
        return rotar_izquierda(raiz)

    return raiz


def buscar(raiz, valor):
    if not raiz or raiz.valor == valor:
        return raiz

    if valor < raiz.valor:
        return buscar(raiz.izq, valor)

    return buscar(raiz.der, valor)


def nodo_minimo(nodo):
    actual = nodo
    while actual.izq:
        actual = actual.izq
    return actual


def eliminar(raiz, valor):
    if not raiz:
        return raiz

    if valor < raiz.valor:
        raiz.izq = eliminar(raiz.izq, valor)
    elif valor > raiz.valor:
        raiz.der = eliminar(raiz.der, valor)
    else:
        if not raiz.izq:
            return raiz.der
        elif not raiz.der:
            return raiz.izq

        temp = nodo_minimo(raiz.der)
        raiz.valor = temp.valor
        raiz.der = eliminar(raiz.der, temp.valor)

    raiz.altura = 1 + max(altura(raiz.izq), altura(raiz.der))
    fb = balance(raiz)

    if fb > 1 and balance(raiz.izq) >= 0:
        return rotar_derecha(raiz)

    if fb > 1 and balance(raiz.izq) < 0:
        raiz.izq = rotar_izquierda(raiz.izq)
        return rotar_derecha(raiz)

    if fb < -1 and balance(raiz.der) <= 0:
        return rotar_izquierda(raiz)

    if fb < -1 and balance(raiz.der) > 0:
        raiz.der = rotar_derecha(raiz.der)
        return rotar_izquierda(raiz)

    return raiz

def imprimir_arbol(nodo, nivel=0, prefijo="Raiz: "):
    if nodo is not None:
        print(" " * (nivel * 4) + prefijo + str(nodo.valor))
        if nodo.izq or nodo.der:
            imprimir_arbol(nodo.izq, nivel + 1, "Izq: ")
            imprimir_arbol(nodo.der, nivel + 1, "Der: ")