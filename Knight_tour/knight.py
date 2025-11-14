# knight.py
import random  # 👈 Ajouté ici
from chromosome import Chromosome
from constants import BOARD_SIZE, CHROMOSOME_LENGTH, KNIGHT_MOVES

class Knight:
    def __init__(self, chromosome=None):
        self.chromosome = chromosome if chromosome else Chromosome()
        self.position = (0, 0)
        self.path = [(0, 0)]
        self.fitness = 0

    def move_forward(self, direction):
        x, y = self.position
        dx, dy = KNIGHT_MOVES[direction - 1]  # direction est 1-8, donc -1 pour l'index
        self.position = (x + dx, y + dy)

    def move_backward(self, direction):
        x, y = self.position
        dx, dy = KNIGHT_MOVES[direction - 1]
        self.position = (x - dx, y - dy)

    def check_moves(self):
        self.position = (0, 0)
        self.path = [(0, 0)]
        self.fitness = 0

        use_forward_cycle = random.choice([True, False])  # ✅ Maintenant défini
        forward_order = [5, 6, 7, 8, 1, 2, 3, 4]
        backward_order = [3, 2, 1, 8, 7, 6, 5, 4]
        cycle_order = forward_order if use_forward_cycle else backward_order

        for gene in self.chromosome.genes:
            original_direction = gene
            current_direction = gene
            move_found = False

            for attempt in range(8):
                self.move_forward(current_direction)
                x, y = self.position

                if 0 <= x < BOARD_SIZE and 0 <= y < BOARD_SIZE and (x, y) not in self.path:
                    self.path.append((x, y))
                    self.fitness += 1
                    move_found = True
                    break
                else:
                    self.move_backward(current_direction)
                    current_direction = cycle_order[(cycle_order.index(current_direction) + 1) % 8]

            if not move_found:
                break  # Arrêter si on ne peut plus avancer

    def evaluate_fitness(self):
        return self.fitness