# main.py

from avl import insertar, buscar, eliminar, imprimir_arbol

raiz = None

# Crear árbol base
valores = [50, 30, 70, 20, 40, 60, 80]
for v in valores:
    raiz = insertar(raiz, v)

while True:
    print("\n--- MENÚ AVL ---")
    print("1. Buscar")
    print("2. Insertar")
    print("3. Eliminar")
    print("4. Salir")

    opcion = input("Opción: ")

    if opcion == "1":
        valor = int(input("Buscar: "))
        if buscar(raiz, valor):
            print("Sí existe")
        else:
            print("No existe")
        imprimir_arbol(raiz)

    elif opcion == "2":
        valor = int(input("Insertar: "))
        raiz = insertar(raiz, valor)
        print("Insertado")
        imprimir_arbol(raiz)

    elif opcion == "3":
        valor = int(input("Eliminar: "))
        raiz = eliminar(raiz, valor)
        print("Eliminado")
        imprimir_arbol(raiz)

    elif opcion == "4":
        break

    else:
        print("Opción inválida")