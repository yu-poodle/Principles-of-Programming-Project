import pygame
from random import choice
from settings import *


class Enemy(pygame.sprite.Sprite):
    def __init__(self, pos, groups, player, image_path, speed, hp):
        super().__init__(groups)
        self.player = player
        self.speed = speed
        self.max_hp = hp
        self.hp = hp

        self.frames = self.load_frames(image_path)
        self.state = 'down'
        self.frame_index = 0
        self.image = self.frames[self.state][0]
        self.rect = self.image.get_frect(center=pos)

        self.direction = pygame.Vector2()

    def load_frames(self, image_path):
        sheet = pygame.image.load(image_path).convert_alpha()
        bbox_all = sheet.get_bounding_rect(min_alpha=10)
        frame_w = bbox_all.width // 4
        frame_h = bbox_all.height // 4

        frames = {'down': [], 'up': [], 'right': [], 'left': []}
        rows = ['down', 'up', 'right', 'left']

        for row_index, state in enumerate(rows):
            for col_index in range(4):
                x = bbox_all.left + col_index * frame_w
                y = bbox_all.top + row_index * frame_h
                raw = sheet.subsurface((x, y, frame_w, frame_h))
                bbox = raw.get_bounding_rect(min_alpha=10)
                if bbox.width > 0 and bbox.height > 0:
                    trimmed = raw.subsurface(bbox)
                    frame = pygame.Surface((frame_w, frame_h), pygame.SRCALPHA)
                    frame.blit(trimmed, ((frame_w - bbox.width) // 2, frame_h - bbox.height))
                else:
                    frame = raw
                frame = pygame.transform.scale(frame, (84, 90))
                frames[state].append(frame)

        return frames

    def take_damage(self, amount):
        self.hp -= amount
        if self.hp <= 0:
            self.hp = 0
            self.kill()

    def move(self, dt):
        pass

    def animate(self, dt):
        if self.direction.x != 0:
            self.state = 'right' if self.direction.x > 0 else 'left'
        elif self.direction.y != 0:
            self.state = 'down' if self.direction.y > 0 else 'up'

        if self.direction.length() > 0:
            self.frame_index += 8 * dt
        else:
            self.frame_index = 0
        self.image = self.frames[self.state][int(self.frame_index) % len(self.frames[self.state])]

    def update(self, dt):
        self.move(dt)
        self.animate(dt)


class SeaLice(Enemy):
    def __init__(self, pos, groups, player):
        super().__init__(pos, groups, player, 'images/Enemies/sea_lice.png', speed=150, hp=30)

    def move(self, dt):
        player_pos = pygame.Vector2(self.player.rect.center)
        pos = pygame.Vector2(self.rect.center)
        diff = player_pos - pos
        if diff.length() > 0:
            self.direction = diff.normalize()
        else:
            self.direction = pygame.Vector2()
        self.rect.center += self.direction * self.speed * dt


class SeaSnail(SeaLice):
    def __init__(self, pos, groups, player):
        Enemy.__init__(self, pos, groups, player, 'images/Enemies/sea_snail.png', speed=70, hp=100)


class MantisShrimp(Enemy):
    def __init__(self, pos, groups, player):
        super().__init__(pos, groups, player, 'images/Enemies/mantis_shrimp.png', speed=320, hp=60)
        self.timer = pygame.time.get_ticks()
        self.dash_dir = pygame.Vector2()
        self.is_dashing = False

    def move(self, dt):
        now = pygame.time.get_ticks()
        if not self.is_dashing:
            self.direction = pygame.Vector2()
            if now - self.timer >= 1500:
                diff = pygame.Vector2(self.player.rect.center) - pygame.Vector2(self.rect.center)
                self.dash_dir = diff.normalize() if diff.length() > 0 else pygame.Vector2(1, 0)
                self.is_dashing = True
                self.timer = now
        else:
            self.direction = self.dash_dir
            self.rect.center += self.dash_dir * self.speed * dt
            if now - self.timer >= 400:
                self.is_dashing = False
                self.timer = now


class Starfish(Enemy):
    def __init__(self, pos, groups, player):
        super().__init__(pos, groups, player, 'images/Enemies/starfish.png', speed=180, hp=40)
        self.direction = pygame.Vector2(choice([-1, 1]), choice([-1, 1])).normalize()

    def move(self, dt):
        self.rect.center += self.direction * self.speed * dt

        if self.rect.left <= 0:
            self.rect.left = 0
            self.direction.x *= -1
        elif self.rect.right >= window_width:
            self.rect.right = window_width
            self.direction.x *= -1

        if self.rect.top <= 0:
            self.rect.top = 0
            self.direction.y *= -1
        elif self.rect.bottom >= window_height:
            self.rect.bottom = window_height
            self.direction.y *= -1
