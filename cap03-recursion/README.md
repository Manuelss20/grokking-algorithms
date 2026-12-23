# Capítulo 3: Recursión

Notas y código del capítulo 3 de *Grokking Algorithms* (1ª edición), en Python.

## Ideas principales

- **Recursión:** una función que se llama a sí misma para resolver una versión más pequeña del mismo problema.
- **Caso base:** cuando ya se sabe la respuesta y la función deja de llamarse.
- **Caso recursivo:** cuando la función se llama a sí misma, acercándose al caso base.
- **Pila (stack):** el último en entrar es el primero en salir. Operaciones: *push* (poner arriba) y *pop* (quitar lo de arriba).
- **Pila de llamadas (call stack):** cada llamada tiene su propia caja con sus propias variables. Si una función llama a otra, queda en pausa hasta que la otra termine.

## Ejercicio: `suma_hasta(n)`

Suma los números de 1 a `n` sin usar ciclos.

```python
def suma_hasta(n):
    if n == 0:                        # caso base
        return 0
    else:                             # caso recursivo
        return n + suma_hasta(n - 1)


print(suma_hasta(5))  # 15
```

### Cómo se resuelve `suma_hasta(3)`

Primero se apilan las llamadas:

```
suma_hasta(0)   caso base, devuelve 0    <- arriba
suma_hasta(1)   espera: 1 + ?
suma_hasta(2)   espera: 2 + ?
suma_hasta(3)   espera: 3 + ?            <- abajo
```

Después se resuelven de arriba hacia abajo:

| Sale de la pila | Calcula | Devuelve |
|---|---|---|
| `suma_hasta(0)` | caso base | 0 |
| `suma_hasta(1)` | 1 + 0 | 1 |
| `suma_hasta(2)` | 2 + 1 | 3 |
| `suma_hasta(3)` | 3 + 3 | 6 |

### Big O

- **Tiempo: O(n).** Hay una llamada por cada número de `n` hasta 0. Si `n` crece 10 veces, el trabajo también.
- **Memoria: O(n).** Las llamadas se quedan apiladas hasta llegar al caso base.

## El orden importa: código después de la llamada

```python
def misterio(n):
    if n == 0:
        return
    misterio(n - 1)
    print(n)


misterio(3)  # imprime 1, 2, 3 (uno por línea)
```

El `print` está después de la llamada recursiva, así que se ejecuta cuando la pila se va vaciando.

## Error que corregí

Mi primera versión usaba `n == 1` como caso base. Con `suma_hasta(0)` nunca llegaba a 1: seguía con -1, -2, -3... hasta el `RecursionError`. Lo arreglé usando `n == 0`.

Limitación: con números negativos sigue fallando, porque nunca llegan a 0.

## Cuándo no conviene

- Cuando un ciclo es igual de claro: la recursión no es más rápida y usa más memoria.
- Cuando hay demasiadas llamadas: Python permite unas 1000 apiladas por defecto.
