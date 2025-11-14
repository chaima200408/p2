# constants.py

# Taille de l'échiquier
BOARD_SIZE = 8

# Nombre de cases à visiter
TOTAL_CELLS = BOARD_SIZE * BOARD_SIZE

# Nombre de mouvements dans un chromosome (TOTAL_CELLS - 1)
CHROMOSOME_LENGTH = TOTAL_CELLS - 1

# Mouvements possibles du cavalier (dx, dy)
KNIGHT_MOVES = [
    (-2, 1),   # up-right
    (-1, 2),   # right-up
    (1, 2),    # right-down
    (2, 1),    # down-right
    (2, -1),   # down-left
    (1, -2),   # left-down
    (-1, -2),  # left-up
    (-2, -1)   # up-left
]

# Paramètres de l'algorithme génétique
POPULATION_SIZE = 50
MAX_GENERATIONS = 1000
MUTATION_RATE = 0.01
TOURNAMENT_SIZE = 3
TARGET_FITNESS = TOTAL_CELLS

# Paramètres graphiques
CELL_SIZE = 60
WIDTH = BOARD_SIZE * CELL_SIZE
HEIGHT = BOARD_SIZE * CELL_SIZE + 100  # +100 pour afficher les boutons et les logs
FPS = 60