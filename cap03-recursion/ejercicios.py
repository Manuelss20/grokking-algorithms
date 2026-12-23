# Capítulo 3: Recursión
# Ejercicios de práctica, todos recursivos y sin ciclos.


# ---------------------------------------------------------------
# 1. suma_hasta(n)
# Suma los números de 1 a n.
# Big O: O(n), una llamada por cada número.
# No funciona con negativos: nunca llegan al caso base.
# ---------------------------------------------------------------

def suma_hasta(n):
    if n == 0:                            # caso base
        return 0
    else:                                 # caso recursivo
        return n + suma_hasta(n - 1)


# ---------------------------------------------------------------
# 2. potencia(base, exp)
# Calcula base elevado a exp, sin usar **.
# En cada llamada, exp baja y base se queda igual.
# Big O: O(exp)
# No funciona con exponentes negativos.
# ---------------------------------------------------------------

def potencia(base, exp):
    if exp == 0:                          # caso base: base^0 = 1
        return 1
    else:                                 # caso recursivo
        return base * potencia(base, exp - 1)


# ---------------------------------------------------------------
# 3. rebote(n)
# Imprime de n hasta 1 y luego de regreso hasta n.
# No devuelve un valor: imprime directamente.
# Big O: O(n)
# No funciona con negativos.
# ---------------------------------------------------------------

def rebote(n):
    if n == 0:                            # caso base: no imprime nada
        return
    print(n)                              # de bajada: la pila se llena
    rebote(n - 1)
    print(n)                              # de regreso: la pila se vacía


# ---------------------------------------------------------------
# 4. contar_digitos(n)
# Cuenta los dígitos de n sin convertirlo a texto.
# n // 10 quita el último dígito: 4825 // 10 da 482.
# Big O: O(log n), porque n se divide entre 10 en cada llamada.
# No funciona con negativos.
# ---------------------------------------------------------------

def contar_digitos(n):
    if n // 10 == 0:                      # caso base: queda un dígito
        return 1
    else:                                 # mi dígito + los que faltan
        return 1 + contar_digitos(n // 10)


# ---------------------------------------------------------------
# Pruebas
# ---------------------------------------------------------------

print("suma_hasta")
print(suma_hasta(5))              # 15
print(suma_hasta(0))              # 0

print("potencia")
print(potencia(5, 3))             # 125
print(potencia(7, 0))             # 1

print("rebote")
rebote(3)                         # 3 2 1 1 2 3 (uno por línea)

print("contar_digitos")
print(contar_digitos(7))          # 1
print(contar_digitos(9900344))    # 7
