pasos = 0

for i in range (1,11):
    if i %2 == 1:
        pasos+= 1
        print(i)
        
print("el numero de pasos es:",pasos)

# otro mas con @

#for ch in "john.smith@pythoninstitute.org":
#   if ch == "@":
#      break
# print(ch, end = "")        # Línea de código.
# Línea de código.

# lo mismo pero con continue

for digit in "0165031806510":
        if digit == "0":
            print("x", end="")
            continue
        print(digit, end="")
        # Línea de código.
        # Línea de código.
    # Línea de código.
