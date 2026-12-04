def main():
    mi_lista = [1, 3, 5, 7, 9]  # debe estar ordenada

    print(busqueda_binaria(mi_lista, 3))   # 1
    print(busqueda_binaria(mi_lista, 9))   # 4
    print(busqueda_binaria(mi_lista, -1))  # None


def busqueda_binaria(lista, objetivo):
    # Regresa el índice de 'objetivo', o None si no está. O(log n).
    izquierda = 0
    derecha = len(lista) - 1  # último índice válido

    while izquierda <= derecha:  # <= porque si son iguales aún queda un elemento por revisar
        medio = (izquierda + derecha) // 2
        opcion = lista[medio]  # valor, no posición

        if opcion == objetivo:
            return medio
        elif opcion > objetivo:
            derecha = medio - 1    # el objetivo está a la izquierda
        else:
            izquierda = medio + 1  # el objetivo está a la derecha

    return None  # los marcadores se cruzaron: no está


if __name__ == "__main__":  # corre main() solo si ejecutas este archivo directamente
    main()
