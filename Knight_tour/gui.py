# gui.py
import pygame
from constants import BOARD_SIZE, CELL_SIZE, WIDTH, HEIGHT, FPS

class GUI:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("AI Knight's Tour - Genetic Algorithm")
        self.clock = pygame.time.Clock()

        # Polices modernes (réduites pour mieux tenir)
        self.font = pygame.font.SysFont("Arial", 20, bold=True)  # Réduit à 20
        self.small_font = pygame.font.SysFont("Arial", 16)

        # Palette de couleurs vives, harmonieuses et modernes (ajustée)
        self.colors = {
            "bg": (10, 15, 25),                # Bleu nuit profond
            "dark_square": (40, 50, 70),       # Bleu foncé doux
            "light_square": (70, 90, 110),     # Bleu clair doux
            "visited_start": (100, 230, 255),  # Cyan vif
            "visited_end": (255, 120, 220),    # Rose fluo
            "current": (255, 215, 0),          # Doré vif
            "text": (245, 245, 255),           # Blanc lumineux
            "button_idle": (90, 190, 90),      # Vert fluo doux
            "button_hover": (110, 220, 110),   # Vert fluo clair
            "button_text": (250, 250, 250),
            "border": (90, 170, 245),          # Bleu clair
            "info_bg": (25, 35, 55, 210),      # Fond info transparent
            "info_border": (90, 170, 245),     # Couleur de bordure pour la zone d'info
            "path_number_bg": (240, 240, 240), # Fond blanc pour les numéros sur le chemin
            "path_number_fg": (20, 20, 30),    # Texte noir pour contraste
        }

    def draw_board(self, path):
        # Fond avec dégradé doux
        for y in range(HEIGHT):
            ratio = y / HEIGHT
            r = int(10 * (1 - ratio) + 5 * ratio)
            g = int(15 * (1 - ratio) + 15 * ratio)
            b = int(25 * (1 - ratio) + 35 * ratio)
            pygame.draw.line(self.screen, (r, g, b), (0, y), (WIDTH, y))

        # Dessiner une bordure autour du plateau
        board_rect = pygame.Rect(0, 0, BOARD_SIZE * CELL_SIZE, BOARD_SIZE * CELL_SIZE)
        pygame.draw.rect(self.screen, self.colors["border"], board_rect, 3)

        # Dessiner l'échiquier avec bordures lumineuses
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                color = self.colors["light_square"] if (row + col) % 2 == 0 else self.colors["dark_square"]
                rect = pygame.Rect(col * CELL_SIZE, row * CELL_SIZE, CELL_SIZE, CELL_SIZE)
                pygame.draw.rect(self.screen, color, rect)
                pygame.draw.rect(self.screen, self.colors["border"], rect, 1)

        # Dessiner le chemin du cavalier avec un dégradé fluide
        total_steps = len(path)
        if total_steps > 0:
            for i, (x, y) in enumerate(path):
                ratio = i / max(total_steps - 1, 1)
                r = int(self.colors["visited_start"][0] * (1 - ratio) + self.colors["visited_end"][0] * ratio)
                g = int(self.colors["visited_start"][1] * (1 - ratio) + self.colors["visited_end"][1] * ratio)
                b = int(self.colors["visited_start"][2] * (1 - ratio) + self.colors["visited_end"][2] * ratio)
                color = (r, g, b)

                center_x = y * CELL_SIZE + CELL_SIZE // 2
                center_y = x * CELL_SIZE + CELL_SIZE // 2

                # Cercle du chemin
                pygame.draw.circle(self.screen, color, (center_x, center_y), 12)

                # Numéro avec fond blanc pour meilleur contraste
                if total_steps <= 32 or i % 4 == 0:
                    num_text = self.small_font.render(str(i + 1), True, self.colors["path_number_fg"])
                    # Fond du numéro
                    text_rect = num_text.get_rect(center=(center_x, center_y))
                    pygame.draw.circle(self.screen, self.colors["path_number_bg"], (center_x, center_y), 10)
                    self.screen.blit(num_text, text_rect)

        # Dessiner le cavalier à la dernière position (doré, très visible)
        if path:
            x, y = path[-1]
            center_x = y * CELL_SIZE + CELL_SIZE // 2
            center_y = x * CELL_SIZE + CELL_SIZE // 2

            # Cercle doré
            pygame.draw.circle(self.screen, self.colors["current"], (center_x, center_y), 16)
            # Cercle blanc au centre
            pygame.draw.circle(self.screen, (245, 245, 255), (center_x, center_y), 8)

    def draw_info(self, generation, best_fitness, status):
        # Zone d'information en bas, avec bordure
        info_height = 80
        info_y = HEIGHT - info_height
        info_rect = pygame.Rect(0, info_y, WIDTH, info_height)
        info_surface = pygame.Surface((WIDTH, info_height), pygame.SRCALPHA)
        info_surface.fill(self.colors["info_bg"])
        self.screen.blit(info_surface, (0, info_y))
        pygame.draw.rect(self.screen, self.colors["info_border"], info_rect, 2)

        # Afficher les informations avec un padding
        padding = 10
        y_offset = info_y + padding
        info_text = [
            f"🔄 Génération: {generation}",
            f"🎯 Fitness: {best_fitness}/64",
            f"📍 Statut: {status[:30]}..." if len(status) > 30 else f"📍 Statut: {status}"  # Tronquer si trop long
        ]
        for i, text in enumerate(info_text):
            rendered = self.font.render(text, True, self.colors["text"])
            self.screen.blit(rendered, (padding, y_offset + i * 25))

    def draw_buttons(self, mouse_pos):
        button_width = 140
        button_height = 40
        button_x = WIDTH - button_width - 10
        button_y = HEIGHT - button_height - 10
        button_rect = pygame.Rect(button_x, button_y, button_width, button_height)
        color = self.colors["button_hover"] if button_rect.collidepoint(mouse_pos) else self.colors["button_idle"]

        pygame.draw.rect(self.screen, color, button_rect, border_radius=10)
        pygame.draw.rect(self.screen, self.colors["border"], button_rect, 2, border_radius=10)

        start_text = self.font.render("🚀 Lancer AG", True, self.colors["button_text"])
        text_rect = start_text.get_rect(center=button_rect.center)
        self.screen.blit(start_text, text_rect)

    def is_button_clicked(self, pos):
        button_width = 140
        button_height = 40
        button_x = WIDTH - button_width - 10
        button_y = HEIGHT - button_height - 10
        button_rect = pygame.Rect(button_x, button_y, button_width, button_height)
        return button_rect.collidepoint(pos)

    def update_display(self):
        pygame.display.flip()
        self.clock.tick(FPS)