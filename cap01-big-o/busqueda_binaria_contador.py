def main():
    mi_lista = [1, 3, 5, 7, 9]  # debe estar ordenada

    medio, contador = busqueda_binaria(mi_lista, 3)
    print (medio, contador)   # 1 3

    medio, contador = busqueda_binaria(mi_lista, 9)
    print (medio, contador)   # 4 3

    medio, contador = busqueda_binaria(mi_lista, -1)
    print (medio, contador)   # None 2

def busqueda_binaria(lista, objetivo):
    # Regresa (índice de 'objetivo' o None si no está, número de pasos). O(log n).
    izquierda = 0
    derecha = len(lista) - 1  # último índice válido

    contador = 0  # contador de iteraciones
    while izquierda <= derecha:  # <= porque si son iguales aún queda un elemento por revisar
        contador += 1
        medio = (izquierda + derecha) // 2
        opcion = lista[medio]  # valor, no posición

        if opcion == objetivo:
            return medio, contador
        elif opcion > objetivo:
            derecha = medio - 1    # el objetivo está a la izquierda
        else:
            izquierda = medio + 1  # el objetivo está a la derecha

    return None, contador  # los marcadores se cruzaron: no está


if __name__ == "__main__":  # corre main() solo si ejecutas este archivo directamente
    main()
