# tablero de ajedrez
EMPTY = "."
ROOK = "R"
KNIGHT = "N"
BISHOP = "B"
QUEEN = "Q"
KING = "K"
PAWN = "P"

# Tablero vacío
board = [[EMPTY for i in range(8)] for j in range(8)]

# Piezas negras (fila 0 y 1)
board[0][0] = ROOK
board[0][1] = KNIGHT
board[0][2] = BISHOP
board[0][3] = QUEEN
board[0][4] = KING
board[0][5] = BISHOP
board[0][6] = KNIGHT
board[0][7] = ROOK

for i in range(8):
    board[1][i] = PAWN

# Piezas blancas (fila 6 y 7)
for i in range(8):
    board[6][i] = PAWN

board[7][0] = ROOK
board[7][1] = KNIGHT
board[7][2] = BISHOP
board[7][3] = QUEEN
board[7][4] = KING
board[7][5] = BISHOP
board[7][6] = KNIGHT
board[7][7] = ROOK

# Imprimir tablero
print("  A B C D E F G H")
for row_num in range(8):
    print(8 - row_num, end=" ")
    for col in board[row_num]:
        print(col, end=" ")
    print()
    
    
        


# voy 

h = 1
d = 31
espacio_de_muestras = [[0.0 for h in range(24)] for d in range(31)]
# entornos bidimencionales

# Una tabla de cuatro columnas y cuatro filas: un arreglo bidimensional (4x4)

table = [[":(", ":)", ":(", ":)"],
         [":)", ":(", ":)", ":)"],
         [":(", ":)", ":)", ":("],
         [":)", ":)", ":)", ":("]]

print(table)
print(table[0][0], end=" ")  # output: ':('
print(table[0][3],end=" ")  # output: ':)'
print("se acava")
# y tridimencional

# Cubo - un arreglo tridimensional (3x3x3)

cube = [[[':(', 'x', 'x'],
         [':)', 'x', 'x'],
         [':(', 'x', 'x']],

        [[':)', 'x', 'x'],
         [':(', 'x', 'x'],
         [':)', 'x', 'x']],

        [[':(', 'x', 'x'],
         [':)', 'x', 'x'],
         [':)', 'x', 'x']]]

print(cube)
print(cube[0][0][0])  # output: ':('
print(cube[2][2][0])  # output: ':)'


