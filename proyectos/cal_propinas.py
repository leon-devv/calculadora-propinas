cuenta_inicial = int(input("cual fue el total de la cuenta? "))#  100.000
personas = int(input("cuantas personas van a pagar? "))# 2

cuenta_total = float(cuenta_inicial) / personas # si es una persona es el vaor de 100.000
if personas == 1:
    print("total a pagar de:",round(cuenta_total, 0))
    propina = input("desea dejar propina? (si/no) ")
    if propina == "si":
        print("el total a pagar es:",round(cuenta_inicial * 1.10, 0))
    else:
        print("total a pagar de:",round(cuenta_inicial, 0))
else:
    total_mesa = 0
        
    for i in range(int(personas)):
        print("total a pagar de:",round(cuenta_total, 0)    )
        propina = input("desea dejar propina? (si/no) ")
        if propina == "si":
            print("el total a pagar es:",round(cuenta_total * 1.10, 0))
            total_mesa += (cuenta_total * 1.10)
        else:
            print("el total a pagar es:",round(cuenta_total, 0))
            total_mesa += round(cuenta_total, 0)
    print("la mesa pagó:",total_mesa)