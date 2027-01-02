import pygame
from random import randint
from settings import *


class Menu:
    def __init__(self, display_surface):
        self.display_surface = display_surface
        self.clock = pygame.time.Clock()

        # Ocean theme colors (matching the map and pistol shrimp palette)
        self.bg_image = pygame.image.load('images/Menu/Menu.png').convert()
        self.bg_image = pygame.transform.scale(self.bg_image, (window_width, window_height))
        self.title_color = (255, 112, 77)
        self.title_shadow = (74, 21, 27)
        self.button_color = (26, 77, 118)
        self.button_hover = (255, 112, 77)
        self.border_color = (115, 200, 224)
        self.text_color = (245, 250, 255)

        # Fonts
        self.title_font = pygame.font.Font(None, 96)
        self.button_font = pygame.font.Font(None, 48)

        # Buttons
        btn_w, btn_h = 260, 68
        center_x = window_width // 2
        self.play_rect = pygame.Rect(center_x - btn_w // 2, 340, btn_w, btn_h)
        self.quit_rect = pygame.Rect(center_x - btn_w // 2, 435, btn_w, btn_h)
        self.high_score = self.load_high_score()

        # Simple floating bubbles
        self.bubbles = [
            [randint(0, window_width), randint(0, window_height), randint(4, 14), randint(30, 80)]
            for _ in range(25)
        ]

    def draw_button(self, rect, text, hovered):
        color = self.button_hover if hovered else self.button_color
        pygame.draw.rect(self.display_surface, color, rect, border_radius=12)
        pygame.draw.rect(self.display_surface, self.border_color, rect, width=3, border_radius=12)

        label = self.button_font.render(text, True, self.text_color)
        label_rect = label.get_rect(center=rect.center)
        self.display_surface.blit(label, label_rect)

    def update_bubbles(self, dt):
        for bubble in self.bubbles:
            bubble[1] -= bubble[3] * dt
            if bubble[1] + bubble[2] < 0:
                bubble[0] = randint(0, window_width)
                bubble[1] = window_height + bubble[2]

    def draw(self, mouse_pos):
        self.display_surface.blit(self.bg_image, (0, 0))

        # Bubbles
        for x, y, radius, _ in self.bubbles:
            pygame.draw.circle(self.display_surface, (35, 95, 138), (int(x), int(y)), radius, 2)

        # Title with shadow
        shadow = self.title_font.render("PISTOL SHRIMP", True, self.title_shadow)
        title = self.title_font.render("PISTOL SHRIMP", True, self.title_color)
        title_rect = title.get_rect(center=(window_width // 2, 210))
        self.display_surface.blit(shadow, title_rect.move(4, 4))
        self.display_surface.blit(title, title_rect)

        # Buttons
        self.draw_button(self.play_rect, "PLAY", self.play_rect.collidepoint(mouse_pos))
        self.draw_button(self.quit_rect, "QUIT", self.quit_rect.collidepoint(mouse_pos))

        # High score
        hs_text = self.button_font.render(f"HIGH SCORE: {self.high_score}", True, self.text_color)
        self.display_surface.blit(hs_text, hs_text.get_rect(center=(window_width // 2, 550)))

        pygame.display.update()

    def load_high_score(self):
        try:
            with open('highscore.txt', 'r') as f:
                return int(f.read().strip())
        except (FileNotFoundError, ValueError):
            return 0

    def run(self):
        while True:
            dt = self.clock.tick(60) / 1000
            mouse_pos = pygame.mouse.get_pos()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return 'quit'
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if self.play_rect.collidepoint(event.pos):
                        return 'play'
                    if self.quit_rect.collidepoint(event.pos):
                        return 'quit'

            self.update_bubbles(dt)
            self.draw(mouse_pos)
