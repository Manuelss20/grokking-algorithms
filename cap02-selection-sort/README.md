# Capítulo 2: Selection sort

Notas y código del capítulo 2 de *Grokking Algorithms* (1.ª edición), en Python.

## Temas

- Cómo funciona la memoria
- Arrays y listas enlazadas
- Ordenamiento por selección (*selection sort*)

## Cómo funciona la memoria

La memoria es como un mueble con millones de cajones. Cada cajón guarda un dato y tiene un número que lo identifica: su **dirección de memoria**. Para guardar varios elementos hay dos formas básicas: **arrays** y **listas enlazadas**.

## Arrays

Los elementos se guardan **contiguos** (uno pegado al otro).

- **Leer por índice es O(1):** la posición se calcula con una cuenta (`inicio + i`), sin recorrer nada.
- **Insertar o borrar es O(n):** hay que recorrer los elementos que siguen y, si no hay espacio, mudar todo a otra parte de la memoria.
- Los índices empiezan en **0**.

## Listas enlazadas

Los elementos pueden estar **en cualquier parte** de la memoria. Cada **nodo** guarda su valor y la dirección del siguiente, como en una búsqueda del tesoro.

- **Insertar o borrar es O(1)** (si ya estás en el lugar): solo se cambian apuntadores.
- **Leer por índice es O(n):** hay que seguir los nodos uno por uno desde el primero (la **cabeza**).

## Comparación

| Operación | Array | Lista enlazada |
|---|---|---|
| Leer | O(1) | O(n) |
| Insertar | O(n) | O(1) |
| Borrar | O(n) | O(1) |

- **Acceso aleatorio** (saltar a cualquier posición): conviene el array.
- **Muchas inserciones o borrados y lectura secuencial**: conviene la lista enlazada.
- La `list` de Python **no** es una lista enlazada: es un **array dinámico**. `lista[i]` es O(1), pero `lista.insert(0, x)` y `lista.pop(0)` son O(n).

## Selection sort

**Idea:** en cada vuelta se busca el elemento menor (o mayor) de lo que queda y se pasa a una lista nueva. Se repite hasta que no queda nada.

Ejemplo ordenando `[5, 3, 6, 2, 10]` de menor a mayor:

| Vuelta | Lo que queda | Menor | Lista ordenada |
|---|---|---|---|
| 1 | `[5, 3, 6, 2, 10]` | 2 | `[2]` |
| 2 | `[5, 3, 6, 10]` | 3 | `[2, 3]` |
| 3 | `[5, 6, 10]` | 5 | `[2, 3, 5]` |
| 4 | `[6, 10]` | 6 | `[2, 3, 5, 6]` |
| 5 | `[10]` | 10 | `[2, 3, 5, 6, 10]` |

### Big O: O(n²)

- Encontrar el menor o el mayor revisa toda la lista: **O(n)**.
- Eso se repite n veces: **n × n = O(n²)**.
- En realidad se revisan n, n−1, n−2… elementos (≈ ½ × n²), pero en Big O se ignoran las constantes.
- Si la lista crece **k** veces, el tiempo crece **k²** veces. Si 1,000 elementos tardan 1 s, 2,000 tardan ≈ 4 s y 10,000 tardan ≈ 100 s.
- Tarda lo mismo aunque la lista ya esté ordenada.

## Código

`selection_sort.py` ordena de **mayor a menor**, por ejemplo artistas por número de reproducciones:

- `find_greatest(arr)`: devuelve el **índice** del elemento mayor.
- `selection_sort(arr)`: saca el mayor con `pop` en cada vuelta y lo agrega a una lista nueva.

```bash
python selection_sort.py
# [156, 141, 111, 94, 88, 61, 35]
```

## Lo que aprendí

- `find_greatest` devuelve la **posición** del mayor, no su valor, porque `pop` necesita el índice.
- `range(len(arr))` se calcula una sola vez, al inicio del `for`, aunque la lista se vaya haciendo más chica.
- `pop` **vacía la lista original**. Para conservarla, se puede trabajar sobre una copia con `arr = arr[:]`.
- Selection sort sirve para listas pequeñas y para entender el ordenamiento. Para listas grandes conviene `sorted()` de Python (O(n log n)) o quicksort (capítulo 4).
