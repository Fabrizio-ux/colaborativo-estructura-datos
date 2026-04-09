import random


def mostrar_arreglo(arreglo, titulo):
    print(f"\n{titulo}")
    print(arreglo)


def busqueda_lineal(arreglo, valor_buscado):
    for i in range(len(arreglo)):
        if arreglo[i] == valor_buscado:
            return i
    return -1


def trabajo_con_arreglos():
    print("========== ARREGLOS ==========")

    # 1. Declaración e inicialización
    arreglo = [random.randint(1, 100) for _ in range(10)]
    mostrar_arreglo(arreglo, "Arreglo original con valores aleatorios:")

    # 2. Recorrido con for clásico
    print("\nRecorrido con for clásico:")
    for i in range(len(arreglo)):
        print(f"Posición {i}: {arreglo[i]}")

    # 3. Recorrido con for-each
    print("\nRecorrido con for-each:")
    for valor in arreglo:
        print(valor)

    # 4. Cambiar impares por cero
    arreglo_impares_cero = arreglo.copy()
    for i in range(len(arreglo_impares_cero)):
        if arreglo_impares_cero[i] % 2 != 0:
            arreglo_impares_cero[i] = 0
    mostrar_arreglo(arreglo_impares_cero, "Arreglo cambiando impares por cero:")

    # 5. Multiplicar por el índice
    arreglo_por_indice = arreglo.copy()
    for i in range(len(arreglo_por_indice)):
        arreglo_por_indice[i] = arreglo_por_indice[i] * i
    mostrar_arreglo(arreglo_por_indice, "Arreglo multiplicando cada valor por su índice:")

    # 6. Búsqueda lineal
    valor_buscado = arreglo[3]
    posicion = busqueda_lineal(arreglo, valor_buscado)

    print(f"\nBúsqueda lineal del valor {valor_buscado}:")
    if posicion != -1:
        print(f"Valor encontrado en la posición {posicion}")
    else:
        print("Valor no encontrado")


def imprimir_matriz(matriz, titulo):
    print(f"\n{titulo}")
    for fila in matriz:
        for valor in fila:
            print(f"{valor}\t", end="")
        print()


def trabajo_con_matrices():
    print("\n========== MATRICES ==========")

    # 1. Crear matriz 3x3 con valores del 1 al 9
    matriz = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]

    imprimir_matriz(matriz, "Matriz original:")

    # 2. Recorrido por columnas
    print("\nRecorrido por columnas:")
    for columna in range(len(matriz[0])):
        for fila in range(len(matriz)):
            print(matriz[fila][columna], end=" ")
        print()

    # 3. Sumar todos los elementos
    suma = 0
    for fila in matriz:
        for valor in fila:
            suma += valor
    print(f"\nSuma total de los elementos: {suma}")

    # 4. Intercambiar la primera fila con la última
    matriz[0], matriz[2] = matriz[2], matriz[0]
    imprimir_matriz(matriz, "Matriz después de intercambiar la primera fila con la última:")


def comparativa_lenguajes():
    print("\n========== COMPARATIVA ==========")
    print("Python permite manejar arreglos mediante listas, que son dinámicas.")
    print("No es necesario definir un tamaño fijo al inicio.")
    print("Python tiene tipado dinámico, por lo que una variable puede cambiar de tipo.")
    print("Esto lo hace flexible, pero también requiere cuidado en la validación de datos.")


def main():
    trabajo_con_arreglos()
    trabajo_con_matrices()
    comparativa_lenguajes()


if __name__ == "__main__":
    main()