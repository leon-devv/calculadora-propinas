c0 = int(input("pon un numero entero que no seea cero o negativo: "))
pasos = 0

if c0 != 1:
    while c0 != 1:
        if c0 % 2 == 0:
            c0 = c0 // 2
        else:
            c0 = 3 * c0 + 1
        pasos += 1
        print(c0)
        

print("El número de pasos necesarios es:", pasos)
word = "Python"
for letter in word:
    print(letter, end="*")

# Ejemplo 2
for i in range(1, 10):
    if i % 2 == 1:
        print(i)