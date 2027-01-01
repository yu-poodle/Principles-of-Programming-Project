import pygame
from random import sample
from settings import *


def apply_rapid_fire(player, game):
    game.cooldown = max(120, int(game.cooldown * 0.7))


def apply_heavy_claws(player, game):
    player.bullet_damage += 5


def apply_swift_swim(player, game):
    player.speed += 10


def apply_thick_shell(player, game):
    player.max_hp += 40
    player.hp = player.max_hp


def apply_fresh_tide(player, game):
    player.hp = player.max_hp


POWERUPS = [
    {"name": "RAPID FIRE", "desc": "Shoot 30% faster", "apply": apply_rapid_fire},
    {"name": "HEAVY CLAWS", "desc": "+5 Bullet Damage", "apply": apply_heavy_claws},
    {"name": "SWIFT SWIM", "desc": "+10 Move Speed", "apply": apply_swift_swim},
    {"name": "THICK SHELL", "desc": "+40 Max HP & Full Heal", "apply": apply_thick_shell},
    {"name": "FRESH TIDE", "desc": "Restore Full HP", "apply": apply_fresh_tide},
]


class PowerUpScreen:
    def __init__(self, display_surface):
        self.display_surface = display_surface
        self.bg_snapshot = display_surface.copy()
        self.clock = pygame.time.Clock()
        self.choices = sample(POWERUPS, 3)

        self.title_font = pygame.font.Font(None, 72)
        self.name_font = pygame.font.Font(None, 36)
        self.desc_font = pygame.font.Font(None, 28)

        card_w, card_h, gap = 240, 380, 50
        total_w = 3 * card_w + 2 * gap
        start_x = (window_width - total_w) // 2
        y = 200
        self.card_rects = [
            pygame.Rect(start_x + i * (card_w + gap), y, card_w, card_h)
            for i in range(3)
        ]

    def draw(self, mouse_pos):
        # Show frozen game frame underneath an eerie translucent abyss overlay
        self.display_surface.blit(self.bg_snapshot, (0, 0))
        overlay = pygame.Surface((window_width, window_height), pygame.SRCALPHA)
        overlay.fill((4, 10, 18, 165))
        self.display_surface.blit(overlay, (0, 0))

        title_shadow = self.title_font.render("CHOOSE A POWER-UP", True, (0, 0, 0))
        title = self.title_font.render("CHOOSE A POWER-UP", True, (170, 220, 215))
        title_rect = title.get_rect(center=(window_width // 2, 120))
        self.display_surface.blit(title_shadow, title_rect.move(4, 4))
        self.display_surface.blit(title, title_rect)

        for rect, powerup in zip(self.card_rects, self.choices):
            hovered = rect.collidepoint(mouse_pos)
            card_surface = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
            bg = (22, 52, 62, 235) if hovered else (8, 18, 28, 220)
            border = (140, 240, 220) if hovered else (60, 110, 125)
            pygame.draw.rect(card_surface, bg, (0, 0, rect.width, rect.height), border_radius=12)
            pygame.draw.rect(card_surface, border, (0, 0, rect.width, rect.height), width=3, border_radius=12)
            self.display_surface.blit(card_surface, rect.topleft)

            name_color = (185, 255, 235) if hovered else (210, 225, 230)
            name = self.name_font.render(powerup["name"], True, name_color)
            desc = self.desc_font.render(powerup["desc"], True, (160, 195, 200))
            self.display_surface.blit(name, name.get_rect(center=(rect.centerx, rect.centery - 30)))
            self.display_surface.blit(desc, desc.get_rect(center=(rect.centerx, rect.centery + 30)))

        pygame.display.update()

    def run(self, player, game):
        while True:
            self.clock.tick(60)
            mouse_pos = pygame.mouse.get_pos()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return 'quit'
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    for rect, powerup in zip(self.card_rects, self.choices):
                        if rect.collidepoint(event.pos):
                            powerup["apply"](player, game)
                            return 'picked'

            self.draw(mouse_pos)
