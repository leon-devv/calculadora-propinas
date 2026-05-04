secret_number = 777

print(
"""
+================================+
| ¡Bienvenido a mi juego, muggle!|
| Introduce un número entero     |
| y adivina qué número he        |
| elegido para ti.               |
|¿Cuál es el número secreto?     |
+================================+
""")

numero = int(input("adivina:"))

while numero != secret_number:
    print("¡Ja, ja! ¡Estás atrapado en mi bucle!")
    
    numero = int(input("adivina:"))
    
print("¡Bien hecho, muggle! Eres libre ahora.")

# este salio a la primera :D

#AHORA ESTE ES DE COMO USAR FOR Y RANGE 
import time #es como para que salga con delay

for tiempo in range(1,6):
    time.sleep(1) # los segundos de delay
    print(tiempo,"mississippi")
    
print("Lista o no, aquí vengo!")
# Escribe un bucle for que cuente hasta cinco.
    # Cuerpo del bucle: imprime el número de iteración del bucle y la palabra "Mississippi".
    # Cuerpo del bucle, emplea : time.sleep(1)

# Escribe una función print con el mensaje final.


#break y continue

# break - ejemplo

print("La instrucción break:")
for i in range(1, 7,2):#[1,3,5] en el 3 se acava el bucle porque se cumple la condicion del if, si fuera un 4 o 5 el bucle continuaria hasta el 5   
    if i == 3:
        break
    print("Dentro del bucle.", i)
print("Fuera del bucle.")


# continue - ejemplo

print("\nLa instrucción continue:")
for i in range(1, 7,2):#[1,3,5] en el 3 se salta el print pero el bucle continua hasta el 5 porque se cumple la condicion del if, si fuera un 4 o 5 el bucle continuaria hasta el 5 
    if i == 3:
        continue
    print("Dentro del bucle.", i)
print("Fuera del bucle.")

# el devorador de vocales con continue y    break

user_word = input("Introduce una palabra: ")

for letter in user_word:
    if letter == "A" or letter == "a":
        continue
    elif letter == "E" or letter == "e":
        continue
    elif letter == "I" or letter == "i":
        continue
    elif letter == "O" or letter == "o":
        continue
    elif letter == "U" or letter == "u":
        continue
    else:
        print(letter)
        
#la altura de la torre

blocks = int(input("Ingresa el número de bloques: "))
height = 0   # capas completadas
layer = 1   # bloques necesarios para completar la capa actual
while blocks >= layer:
    blocks -= layer   # resto los bloques usados
    height += 1       # subo una capa
    layer += 1        # la siguiente capa necesita un bloque más

print("La altura de la pirámide es:", height)

# desparche e improvisacion 

a = int(input("dame un numero: "))


if a %2 == 0:
    print("tus numeros pares son: ")
    for i in range(1,a+1):
        if i % 2 ==0:
            print(i,end=",")
            
print("tus numeros impares son: ")
for i in range(1,a+1):
    if i % 2 == 1:
        print(i,end=",")