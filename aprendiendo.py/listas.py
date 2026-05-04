#¿Cómo cambias el valor de un elemento elegido en la lista?

#Vamos a asignar un nuevo valor del primer elemento en la lista. Lo hacemos de esta manera:


numbers = [10, 5, 7, 2, 1]
print("Contenido de la lista:", numbers)  # Imprimiendo contenido de la lista original. 
numbers[0] = 111
print("Nuevo contenido de la lista: ", numbers)  # Contenido actual de la lista.

numbers[1] = numbers[4]
print("Nuevo contenido de la lista: ", numbers)

print("\nLongitud de la lista:", len(numbers))  # Imprimiendo la longitud de la lista.

#laboratorio de listas

hat_list = [1, 2, 3, 4, 5]  # Esta es una lista existente de números ocultos en el sombrero.
numero = int(input("Ingresa un número para reemplazar el del centro: "))
# Paso 1: escribe una línea de código que solicite al usuario
# reemplazar el número de en medio con un número entero ingresado por el usuario.
hat_list[2] = numero

# Paso 2: escribe aquí una línea de código que elimine el último elemento de la lista.
del hat_list[-1]
# Paso 3: escribe aquí una línea de código que imprima la longitud de la lista existente.

print("Longitud de la lista:", len(hat_list))

# palabra del()

my_list = [10, 8, 6, 4, 2]
del my_list[1:3]
print(my_list)

# operador in y not in 

my_list = [0, 3, 12, 8, 2]

print(5 in my_list) #true
print(5 not in my_list)#false 
print(12 in my_list)#false 

# condiciones con listas 

my_list = [17, 3, 11, 5, 1, 89, 7, 15, 13]
largest = my_list[0]

for i in my_list:
    if i > largest:
        largest = i

print(largest)

# datos repetidos en listas

my_list = [1, 2, 4, 4, 1, 4, 2, 6, 2, 9]
new_list = []

for i in my_list:
    if i not in new_list:
        new_list += [i]
    
    
    
    
    
print("La lista con elementos únicos:")
print(new_list)

my_list = [1, 2, 4, 4, 1, 4, 2, 6, 2, 9]
new_list = list(set(my_list))
print("La lista con elementos únicos:")
print(new_list)



"""
    bueno,aqui un par de apuntes importantes ,en las listas se dividen los datos en ,0 en aadelante
    es decir "lista = [2,5,0,6,7] seria [0,1,2,3,4]"
    
    la funcion "set"puede eliminar datos repetidos en listas o en general
    
    "del" elimina datos de listas ejemplo "del lista1[0]" eliminaria el dato 0 de la lista 
    
    list_1 = ["A", "B", "C"]
list_2 = list_1
list_3 = list_2

del_list_1[0]

del list_2[0]

print(list_3)
    
    eso seria "c"
    
    
    y esto [:] elimina todos los datos al igual que tambien los copia todos por si lo necescito por lo que sea 
    
"""

# monda no entiendo

list_1 = ["A", "B", "C"]
list_2 = list_1[:]
list_3 = list_2[:]

del list_1[0]
del list_2[0]

print(list_3)

# esto es igual a ["A", "B", "C"]


# ejercicio 

my_list = [1, 2, "in", True, "ABC"]

print(1 in my_list)  # output True
print("A" not in my_list)  # output True
print(3 not in my_list)  # output True
print(False in my_list)  # output False

