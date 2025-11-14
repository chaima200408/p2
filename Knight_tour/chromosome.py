# chromosome.py
import random
from constants import CHROMOSOME_LENGTH

class Chromosome:
    def __init__(self, genes=None):
        if genes is None:
            self.genes = [random.randint(1, 8) for _ in range(CHROMOSOME_LENGTH)]
        else:
            self.genes = genes.copy()

    def crossover(self, partner):
        crossover_point = random.randint(1, CHROMOSOME_LENGTH - 1)
        child_genes = self.genes[:crossover_point] + partner.genes[crossover_point:]
        return Chromosome(child_genes)

    def mutation(self, mutation_rate=0.01):
        for i in range(len(self.genes)):
            if random.random() < mutation_rate:
                self.genes[i] = random.randint(1, 8)