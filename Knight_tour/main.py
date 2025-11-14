# main.py
import pygame
from population import Population
from constants import MAX_GENERATIONS, TARGET_FITNESS
from gui import GUI

def main():
    gui = GUI()
    population = None
    running = True
    solving = False
    best_knight = None
    generation = 0
    status = "En attente..."

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                if gui.is_button_clicked(event.pos):
                    population = Population()
                    solving = True
                    generation = 0
                    status = "En cours..."

        if solving:
            population.check_population()
            best_knight, best_fitness = population.evaluate()

            status = f"Génération {generation + 1}, Fitness: {best_fitness}"
            generation += 1

            if best_fitness == TARGET_FITNESS:
                status = "Solution trouvée !"
                solving = False

            if generation >= MAX_GENERATIONS:
                status = "Limite de génération atteinte."
                solving = False
                          # Dessiner l'interface
        path = best_knight.path if best_knight else []
        gui.draw_board(path)
        gui.draw_info(generation, best_knight.fitness if best_knight else 0, status)
        gui.draw_buttons(pygame.mouse.get_pos())
        gui.update_display()
    pygame.quit()

if __name__ == "__main__":
    main()