import pygame
from settings import *


class DeathScreen:
    def __init__(self, display_surface):
        self.display_surface = display_surface
        self.clock = pygame.time.Clock()

        # Ocean theme colors (matching menu.py)
        self.bg_image = pygame.image.load('images/Menu/Death_screen.png').convert()
        self.bg_image = pygame.transform.scale(self.bg_image, (window_width, window_height))
        self.title_color = (220, 60, 60)
        self.title_shadow = (50, 15, 20)
        self.button_color = (26, 77, 118)
        self.button_hover = (255, 112, 77)
        self.border_color = (115, 200, 224)
        self.text_color = (245, 250, 255)

        self.title_font = pygame.font.Font(None, 96)
        self.button_font = pygame.font.Font(None, 44)

        btn_w, btn_h = 280, 64
        center_x = window_width // 2
        self.play_again_rect = pygame.Rect(center_x - btn_w // 2, 340, btn_w, btn_h)
        self.home_rect = pygame.Rect(center_x - btn_w // 2, 430, btn_w, btn_h)

    def draw_button(self, rect, text, hovered):
        color = self.button_hover if hovered else self.button_color
        pygame.draw.rect(self.display_surface, color, rect, border_radius=12)
        pygame.draw.rect(self.display_surface, self.border_color, rect, width=3, border_radius=12)

        label = self.button_font.render(text, True, self.text_color)
        label_rect = label.get_rect(center=rect.center)
        self.display_surface.blit(label, label_rect)

    def draw(self, mouse_pos):
        self.display_surface.blit(self.bg_image, (0, 0))

        self.draw_button(self.play_again_rect, "PLAY AGAIN", self.play_again_rect.collidepoint(mouse_pos))
        self.draw_button(self.home_rect, "HOME SCREEN", self.home_rect.collidepoint(mouse_pos))

        pygame.display.update()

    def run(self):
        while True:
            self.clock.tick(60)
            mouse_pos = pygame.mouse.get_pos()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return 'quit'
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if self.play_again_rect.collidepoint(event.pos):
                        return 'play_again'
                    if self.home_rect.collidepoint(event.pos):
                        return 'home'

            self.draw(mouse_pos)
