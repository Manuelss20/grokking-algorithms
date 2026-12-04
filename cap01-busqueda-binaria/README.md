# Capítulo 1 — Búsqueda binaria

## La idea

La lista tiene que estar ordenada porque se descartan los números en función del número del medio y si este es menor o mayor que nuestro objetivo. Si los números no están ordenados y descartamos los de la derecha, puede que descartemos el objetivo.

En resumen: reviso el elemento de en medio y descarto la mitad donde el objetivo no puede estar. Repito hasta encontrarlo o hasta que no quede nada.

## Big O

| Algoritmo | Peor caso | 1,000,000 elementos | 2,000,000 elementos |
|---|---|---|---|
| Búsqueda simple | O(n) | 1,000,000 pasos | 2,000,000 pasos |
| Búsqueda binaria | O(log n) | 20 pasos | 21 pasos |

- **log₂ n** = cuántas veces puedo partir n a la mitad hasta quedarme con 1. Ej: log₂ 8 = 3 (8 → 4 → 2 → 1).
- Si la lista crece al doble, la binaria solo necesita **un paso más**.
- Ejercicios del libro: 1.1 → 128 nombres = **7** pasos. 1.2 → 256 nombres = **8** pasos.

## Cuándo NO usarla

- **Lista desordenada:** puede decir que algo no está aunque sí esté.
  Ej: buscar 9 en `[9, 1, 7, 3, 5]` → regresa `None`, pero el 9 está en el índice 0.
- **Lista muy chica:** la diferencia con la búsqueda simple es mínima.
- **Buscar una sola vez en una lista desordenada:** ordenarla cuesta más que recorrerla.

## Mis dudas y su respuesta

**¿Por qué `m == objetivo` estaba mal?**
`medio` es la **posición** (número de casillero) y `lista[medio]` es el **valor** (lo que hay dentro). Se compara el valor con el objetivo.

**¿Por qué `derecha = len(lista) - 1` y no `len(lista)`?**
`[1, 3, 5, 7, 9]` tiene 5 elementos, pero los índices van de 0 a 4. `lista[5]` da `IndexError`.

**¿Qué pasa cuando izquierda y derecha valen lo mismo?**
Queda **un** elemento y todavía hay que revisarlo, por eso el `while` usa `<=`.
El ciclo termina cuando se **cruzan** (`izquierda > derecha`): la zona está vacía.

Buscar 4 en `[1, 3, 5, 7, 9]`:

| Vuelta | izquierda | derecha | medio | opcion | Acción |
|---|---|---|---|---|---|
| 1 | 0 | 4 | 2 | 5 | 5 > 4 → derecha = 1 |
| 2 | 0 | 1 | 0 | 1 | 1 < 4 → izquierda = 1 |
| 3 | 1 | 1 | 1 | 3 | 3 < 4 → izquierda = 2 |
| — | 2 | 1 | — | — | se cruzaron → `return None` |

Con `while izquierda < derecha` (sin el `=`), buscar el 3 regresaría `None` aunque sí está.

**¿Qué tiene de raro el código del libro?**
- Está en **Python 2**: `print x` sin paréntesis y `/` en vez de `//`.
- Le falta el `/ 2` en `mid = (low + high)` (error de impresión). Así sigue dando respuestas correctas, pero revisa de uno en uno desde el final: se vuelve **O(n)**.
- Lección: que un código dé el resultado correcto no significa que sea el algoritmo correcto.

**¿Para qué sirve `if __name__ == "__main__":`?**
Corre `main()` solo si ejecuto el archivo directamente. Si otro archivo lo importa, las pruebas no se ejecutan solas.

## Errores que cometí

- Confundir **índice** con **valor** (dos veces: en el código y en una tabla de seguimiento).
- Olvidar el `:` después del `if`.
- No mover los marcadores dentro del `while` → ciclo infinito.

## Preguntas de repaso

1. ¿Por qué la búsqueda binaria necesita una lista ordenada?
2. Haz la tabla de seguimiento para buscar el 7 en `[2, 4, 6, 8, 10, 12, 14]`. ¿Qué regresa y cuántas vueltas da?
3. Con una lista de 1,000,000 elementos: ¿pasos máximos de cada búsqueda? ¿Big O de cada una? ¿Y con 2,000,000?
4. Reto: escribe `busqueda_binaria` desde cero sin ver nada.
