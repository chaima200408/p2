# population.py
import random  # 👈 Ajouté ici
from knight import Knight
from constants import POPULATION_SIZE, TARGET_FITNESS

class Population:
    def __init__(self, population_size=POPULATION_SIZE):
        self.population_size = population_size
        self.generation = 1
        self.knights = [Knight() for _ in range(population_size)]

    def check_population(self):
        for knight in self.knights:
            knight.check_moves()

    def evaluate(self):
        best_knight = None
        best_fitness = -1
        for knight in self.knights:
            fitness = knight.evaluate_fitness()
            if fitness > best_fitness:
                best_fitness = fitness
                best_knight = knight
        return best_knight, best_fitness

    def tournament_selection(self, k=3):
        selected = random.sample(self.knights, k)  # ✅ Maintenant défini
        return max(selected, key=lambda knight: knight.fitness)

    def create_new_generation(self):
        new_knights = []
        for _ in range(self.population_size):
            parent1 = self.tournament_selection()
            parent2 = self.tournament_selection()
            child_chromosome = parent1.chromosome.crossover(parent2.chromosome)
            child_chromosome.mutation()
            child_knight = Knight(child_chromosome)
            new_knights.append(child_knight)
        self.knights = new_knights
        self.generation += 1