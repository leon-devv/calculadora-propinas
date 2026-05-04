#    & (ampersand) ‒ conjunción a nivel de bits;
#    |  (barra vertical) - disyunción a nivel de bits;
#    ~ (tilde) - negación a nivel de bits;
#    ^ (signo de intercalación) - o exclusivo a nivel de bits (xor).

flag_register = 0b00000000
the_mask = 0b00010000

if flag_register & the_mask:
    print("Mi bit se estableció en 1")# true
else:
    print("Mi bit se restableció a 0")# false
    
    

# bits

var = 17
var_right = var >> 1
var_left = var << 7
print(var, var_left, var_right)

# 