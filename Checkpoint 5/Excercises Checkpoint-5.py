#Excercise 1: Conditionals

for i in range(5):
    print("Número:", i)

#Excercise 2: Suma

def suma(a, b, c):
    return a + b + c

resultado = suma(2, 3, 4)

print("Resultado:", resultado)

#Excercise 3: Lambda

suma_lambda = lambda a, b, c: a + b + c

resultado = suma_lambda(2, 3, 4)

print("Resultado:", resultado)

#Excercise 4: List

nombre = 'Enrique'
lista_nombre = ('Jessica', 'Paul', 'George', 'Henry', 'Adán')

if nombre in lista_nombre:
    print("El nombre está en la lista")
else:
    print("El nombre NO está en la lista")