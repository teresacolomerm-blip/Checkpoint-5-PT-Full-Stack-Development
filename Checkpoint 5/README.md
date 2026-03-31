# Documentación Básica de Python

## Objetivo

Este documento tiene como objetivo proporcionar una explicación profunda, detallada y comprensible de los conceptos fundamentales de Python. Está dirigido a personas que están iniciando en el mundo de la programación y necesiten no solo definicioes, sino comprensión real de cómo y por qué se utilizan estos conceptos en el desarrollo de software.
A lo largo de esta documentación encontrarás:

Explicaciones detalladas
Ejemplos prácticos
Casos de uso reales
Errores comunes
Buenas prácticas

---

## Autor

Teresa

## Contenido

* Condicionales
* Bucles en Python
* Listas por comprensión
* Argumentos
* Funciones Lambda
* pip
* Ejercicios prácticos

---

# ¿Qué es un condicional?

Un **condicional** es una estructura de control que permite que un programa tome decisiones. Dependiendo de si una condición es verdadera o falsa, el programa ejecutará diferentes bloques de código. Los condicionales son fundamentales en programación porque permiten que los programas sean dinámicos, es decir, permite que un programa reaccione a diferentes situaciones, tome decisiones automáticamente y ejecute lógica compleja. Sin ellos, un programa siempre haría exactamente lo mismo sin importar la situación. Gracias a los condicionales, podemos responder a entradas del usuario, validar datos o controlar el flujo de ejecución.  Sin condicionales, todos los programas ejecutarían siempre las mismas instrucciones sin importar el contexto.

# ¿Para qué sirve?
* Validar información (por ejemplo, verificar contraseñas).
* Tomar decisiones automáticas.
* Controlar el comportamiento del programa.

## Sintaxis

```python
if condicion:
    # código si se cumple (si la condición es verdadera)
elif otra_condicion:
    # otra condición (código si la condición se cumple)
else:
    # codigo si ninguna condición se cumple
```

El flujo de un condicional:
if condición → True → Ejecuta código
↓
False → Ejecuta else

## Operadores comunes
* Comparación: ==, !=, >, <, >=, <=
* Lógicos: and, or, not

## Ejemplo

```python
edad = 20

if edad >= 18:
    print("Eres mayor de edad")
else:
    print("Eres menor de edad")
```
## Ejemplo de la vida real

Un condicional es como un semáforo:
    Si está en verde → avanzas
    Si está en rojo → te detienes

# Errores comunes:
* Olvidar los dos puntos `:` al final de la condición.
* Mala indentación del código.
* Usar `=` en lugar de `==`.

---

# Tipos de bucles en Python

Los **bucles** permiten repetir un bloque de código múltiples veces, lo cual es esencial para automatizar datos o tareas repetitivas. Es decir, permiten automatizar procesos y evitar repetir código manualmente. Por lo tanto, gracias a los bucles podemos recorrer listas de datos, ejecutar procesos repetitivos y reducir código innecesario.

## 1. Bucle `for`

Se utiliza cuando sabemos cuántas veces queremos repetir algo o cuando recorremos elementos de una colección o secuencia, es decir, para iterar sobre una colección (listas, strings, etc.).

```python
for i in range(5):
    print(i)
```

## 2. Bucle `while`

Se utiliza cuando no sabemos exactamente cuántas veces se repetirá el proceso. Es decir,se ejecuta mientras se cumpla una condición, es deicr una condición sea verdadera.

```python
contador = 0

while contador < 5:
    print(contador)
    contador += 1
```
Las diferencias clave entre "for" y "while", sería que en el caso de "for" el número de repeticiones conocido mientras que "while" depende de una condición.

## Ejemplo de la vida real

Un bucle es como una lavadora:repite el ciclo hasta que termina el programa seleccionado.

Los bucles son útiles porque:
* Automatizan tareas repetitivas.
* Permiten recorrer datos.
* Reducen la cantidad de código.

# Errores comunes
* Crear bucles infinitos.
* No actualizar la variable del `while`.
* Usar mal la indentación.

---

# ¿Qué es una lista por comprensión?

Una **lista por comprensión** es una forma compacta,simplificada y eficiente que permite crear listas en Python en una sola línea de código, de forma más rápida y elegante. 

Las ventajas de utilizar listas por comprensión son:
* Código más corto (escribir menos código).
* Mayor legibilidad.
* Mejor rendimiento en muchos casos pues permite crear listas más rápido.

## Sintaxis

```python
[expresion for elemento in iterable if condicion]
```

## Ejemplo

```python
numeros = [1, 2, 3, 4, 5]
cuadrados = [n**2 for n in numeros]

print(cuadrados)
```
Comparación con un bucle tradicional: 
```python
cuadrados = []
for n in numeros:
    cuadrados.append(n**2)
```

## Ejemplo vida real

Es como una máquina automática que recibe datos, los transforma y devuelve una lista nueva.

# Errores comunes 
* Hacerlas demasiado complejas (cuando la lógica es compleja y reduce la legibilidad se recomienda no usarlas). 
* No entender la lógica interna.
* Usarlas cuando un bucle sería más claro.
* Usarlas en exceso y hacerlas díficiles de entender.

---

# ¿Qué es un argumento en Python?

Un **argumento** es un valor que se pasa a una función para que esta pueda trabajar con datos externos. Los argumentos son importantes porque permiten crear funciones que sean reutilizables, flexibles y dinámicas/adaptables. 
La principal diferencia entre parámetro y argumento son que "parámetro" es la variable en la definición de la función y "argumento" sería el valor que se pasa al llamar la función.

## Ejemplo

```python
def saludar(nombre):
    print("Hola", nombre)

saludar("Carlos")
```

`"Carlos"` es el argumento.

# Tipos de argumnetos

1. Posicionales

```python
def suma(a, b):
    return a + b
suma(2, 3)
```

2. Por nombre

```python
suma(a=2, b=3)
```

3. Por defecto

```python
def saludar(nombre="Usuario"):
    print(nombre)
```

## Ejemplo vida real
Funciones que reciben datos del usuario, APIs o archivos.

# Errores comunes
* Pasar argumentos o valores incorrectos
* Confundir argumentos con parámetros
* No respetar el orden

---

# ¿Qué es una función Lambda?

Una **función lambda** es una función anónima que se define en una sola línea. Se utiliza para conseguir operaciones rápidas, funciones simples y reducir el código. Aunque tiene sus limitaciones ya que es una única expresión y no son aptas para la lógica.

## Sintaxis

```python
lambda argumentos: expresion
```

## Ejemplo

```python
suma = lambda a, b: a + b
print(suma(3, 5))
```
Se usan las funciones lambda en:
* Funciones pequeñas
* Operaciones rápidas
* Uso con `map()` o `filter()`

## Ejemplo vida real
Tienes una lista de precios y quieres aplicar un descuento rápidamente a todos los productos. En lugar de crear una función completa, puedes usar una función lambda:

```python
precios = [10, 20, 30, 40]
precios_con_descuento = list(map(lambda precio: precio * 0.9, precios))

print(precios_con_descuento)
```
Aquí la función lambda aplica un 10% de descuento a cada precio de forma rápida y directa.

# Errores comunes
* Usarlas en lógica compleja
* Dificultar la lectura del código

---

# ¿Qué es pip?

**pip** es el gestor de paquetes de Python.

Un gestor de paquetes es una herramienta que permite instalar, actualizar y eliminar librerías externas.

Una librería es un conjunto de código ya creado que puedes reutilizar.

Por lo tanto, pip permite instalar librerías externas para ampliar funcionalidades. Es decir, esto permite ampliar las capacidades de Python sin programar todo desde cero. Es improtante porque permite ahorrar tiempo y utilizar soluciones ya desarrolladas.

## Ejemplo

pip install requests

## Ejemplos de librerías o paquetes populares

* numpy --> cálculos matemáticos
* pandas --> análisis de datos
* requests --> consumo de APIs

## Ejemplo de la vida real
Usar pandas para analizar datos o requests para consumir APIs.

---

# Ejercicios Prácticos

## 1. Bucle for

```python
for i in range(5):
    print("Número:", i)
```

---

## 2. Función suma

```python
def suma(a, b, c):
    return a + b + c

print(suma(2, 3, 4))
```

---

## 3. Función lambda equivalente

```python
suma_lambda = lambda a, b, c: a + b + c

print(suma_lambda(2, 3, 4))
```

---

## 4. Verificar nombre en lista

```python
nombre = 'Enrique'
lista_nombre = ('Jessica', 'Paul', 'George', 'Henry', 'Adán')

if nombre in lista_nombre:
    print("El nombre está en la lista")
else:
    print("El nombre NO está en la lista")
```

---

# Conclusión

En esta documentación se han explicado y presentado los conceptos fundamentales de Python necesarios para comenzar en el desarrollo de software, incluyendo estructuras de control, funciones y herramientas esenciales.

Comprender estos elementos permite construir programas más complejos, reutilizables y eficientes, siendo la base para avanzar hacia niveles más avanzados de programación y mejorar como desarrollador.



