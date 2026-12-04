# Capítulo 1 — Notación Big O

## La idea

Big O no mide segundos: mide **cómo crece el número de operaciones** cuando crece el tamaño de la entrada (n).

Bob se equivocó porque la búsqueda simple y la binaria crecen de forma diferente, no son proporcionales. Con 100 elementos la binaria era ~15 veces más rápida, pero con 1,000 millones es ~33 millones de veces más rápida. La diferencia entre dos algoritmos **no es fija**: depende de n.

## Términos

- **n**: tamaño de la entrada (cuántos elementos tiene la lista).
- **Operación**: un paso básico que se repite (revisar un elemento, dibujar una caja).
- **log₂ n**: cuántas veces puedo partir n a la mitad hasta llegar a 1. Ej: log₂ 8 = 3.
- **Peor caso**: lo máximo que puede tardar. Big O describe el peor caso, así que es una garantía.
- **Constante**: un número fijo (como el 26 del abecedario).

## Los 5 tiempos más comunes (del más rápido al más lento)

| Big O | Nombre | Ejemplo | 16 elementos | 1,024 elementos |
|---|---|---|---|---|
| O(log n) | logarítmico | búsqueda binaria | 4 ops | 10 ops |
| O(n) | lineal | búsqueda simple | 16 ops | 1,024 ops |
| O(n log n) | — | quicksort (cap. 4) | 64 ops | 10,240 ops |
| O(n²) | cuadrático | selection sort (cap. 2) | 256 ops | ~1,000,000 ops |
| O(n!) | factorial | agente viajero | ~20 billones de ops | imposible |

- **Agente viajero**: probar todas las rutas entre n ciudades = n! rutas (5 ciudades → 120, 7 → 5,040). No se conoce un algoritmo rápido que lo resuelva exacto.

## Reglas que aprendí

1. **Las constantes se ignoran**: O(n/26), O(n × 26), O(n + 26) → todos son **O(n)**.
2. **Si se suman términos, gana el que crece más rápido**: O(log n + n) → **O(n)**.
3. **O(n log n) es una multiplicación, no una suma**: algo que cuesta log n, hecho n veces.
4. **Un ciclo dentro de otro, ambos sobre toda la lista → O(n²)**:

```python
for a in lista:        # n vueltas
    for b in lista:    # n vueltas por CADA a
        ...            # se ejecuta n × n veces
```

## Comprobación con mi código

Agregué un contador de pasos a mi búsqueda binaria (`busqueda_binaria_contador.py`). Peor caso (buscando un número mayor que todos):

| n | Pasos | log₂ n |
|---|---|---|
| 8 | 4 | 3 |
| 16 | 5 | 4 |
| 128 | 8 | 7 |
| 1,024 | 11 | 10 |
| 1,000,000 | 20 | ≈ 19.9 |

Siempre da **log₂ n + 1**. Big O ignora el +1, así que es O(log n). Con búsqueda simple, un millón de elementos serían un millón de pasos.

Para crear listas ordenadas grandes: `list(range(0, 2 * n, 2))` → n números pares. Cualquier impar seguro no está.

## Ejercicios del libro

- **1.3** Buscar un teléfono a partir de un nombre (directorio ordenado por nombre) → **O(log n)**
- **1.4** Buscar un nombre a partir de un teléfono → **O(n)** (no está ordenado por teléfono)
- **1.5** Leer todos los teléfonos → **O(n)**
- **1.6** Leer solo los de la A → **O(n)**. Yo respondí O(n log n), pero buscar la A y luego leer los nombres son etapas que se **suman**, no se multiplican. Leer los de la A es ~n/26, y las constantes se ignoran.

## Cuándo la búsqueda binaria NO conviene

- **Lista desordenada**: da respuestas incorrectas. Buscar 9 en `[9, 1, 7, 3, 5]` → `None`, aunque está en el índice 0.
- **Lista muy chica**: 5 pasos vs 3, no vale la pena la complejidad extra.
- **Buscar una sola vez en una lista desordenada**: ordenarla (O(n log n) o más) cuesta más que recorrerla (O(n)).

## Errores que cometí

- **Desempaqueté los valores en el orden equivocado**: la función regresa `medio, contador` y yo los recibía como `contador, objetivo`. El programa no tronaba, pero imprimía `4 None` buscando el -1, como si lo hubiera encontrado en la posición 4. `medio` traía el valor de la prueba anterior.
  - Lección: recibir los valores **en el mismo orden** en que la función los regresa, con nombres que digan qué son.
- Dije que "ambos" algoritmos eran logarítmicos: solo la binaria es O(log n); la simple es O(n).
- Confundí suma con multiplicación en el 1.6.

## Preguntas de repaso

1. ¿Por qué Big O describe el peor caso y no el mejor?
2. Haz la tabla de seguimiento (`n` y `pasos` en cada vuelta) de `misterio(32)`. ¿Qué imprime? ¿Cuál es su Big O?

```python
def misterio(n):
    pasos = 0
    while n > 1:
        n = n // 2
        pasos += 1
    return pasos

print(misterio(32))
```

3. Una lista de 1,000 elementos, y para cada uno recorres toda la lista otra vez. ¿Cuántas operaciones? ¿Big O?
4. Reto: ¿por qué buscar `-1` da un paso menos que buscar un número mayor que todos? (Pista: hacia dónde redondea `//`.)
