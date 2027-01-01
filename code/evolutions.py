import pygame
from random import choice, randint, uniform
from enemies import SeaLice, SeaSnail, MantisShrimp, Starfish


def scale_up_enemy(enemy, scale=1.35):
    new_frames = {}
    for state, frames in enemy.frames.items():
        new_frames[state] = [
            pygame.transform.scale(f, (int(f.get_width() * scale), int(f.get_height() * scale)))
            for f in frames
        ]
    enemy.frames = new_frames
    center = enemy.rect.center
    enemy.image = enemy.frames[enemy.state][0]
    enemy.rect = enemy.image.get_frect(center=center)
    enemy.hitbox_rect = enemy.rect.inflate(-36, -36)
    enemy.is_evolved = True


class EvolvedSeaLice(SeaLice):
    def __init__(self, pos, groups, player):
        super().__init__(pos, groups, player)
        self.max_hp = 120
        self.hp = self.max_hp
        self.speed = 210
        scale_up_enemy(self, 1.35)
        self.move_timer = pygame.time.get_ticks()
        self.zigzag_angle = 0

    def move(self, dt):
        now = pygame.time.get_ticks()
        if now - self.move_timer >= randint(700, 1300):
            self.move_timer = now
            self.zigzag_angle = uniform(-50, 50)

        diff = pygame.Vector2(self.player.rect.center) - pygame.Vector2(self.rect.center)
        if diff.length() > 0:
            self.direction = diff.normalize().rotate(self.zigzag_angle)
        self.rect.center += self.direction * self.speed * dt


class EvolvedSeaSnail(SeaSnail):
    def __init__(self, pos, groups, player):
        super().__init__(pos, groups, player)
        self.max_hp = 350
        self.hp = self.max_hp
        self.speed = 80
        scale_up_enemy(self, 1.35)
        self.surge_timer = pygame.time.get_ticks()
        self.is_surging = False

    def move(self, dt):
        now = pygame.time.get_ticks()
        if not self.is_surging and now - self.surge_timer >= randint(1800, 3000):
            self.is_surging = True
            self.speed = 220
            self.surge_timer = now
        elif self.is_surging and now - self.surge_timer >= 600:
            self.is_surging = False
            self.speed = 80
            self.surge_timer = now

        super().move(dt)


class EvolvedMantisShrimp(MantisShrimp):
    def __init__(self, pos, groups, player):
        super().__init__(pos, groups, player)
        self.max_hp = 220
        self.hp = self.max_hp
        self.speed = 460
        scale_up_enemy(self, 1.35)
        self.wait_time = randint(700, 1400)

    def move(self, dt):
        now = pygame.time.get_ticks()
        if not self.is_dashing:
            self.direction = pygame.Vector2()
            if now - self.timer >= self.wait_time:
                diff = pygame.Vector2(self.player.rect.center) - pygame.Vector2(self.rect.center)
                base_dir = diff.normalize() if diff.length() > 0 else pygame.Vector2(1, 0)
                self.dash_dir = base_dir.rotate(uniform(-25, 25))
                self.is_dashing = True
                self.timer = now
        else:
            self.direction = self.dash_dir
            self.rect.center += self.dash_dir * self.speed * dt
            if now - self.timer >= 420:
                self.is_dashing = False
                self.wait_time = randint(700, 1400)
                self.timer = now


class EvolvedStarfish(Starfish):
    def __init__(self, pos, groups, player):
        super().__init__(pos, groups, player)
        self.max_hp = 160
        self.hp = self.max_hp
        self.speed = 300
        scale_up_enemy(self, 1.35)
        self.flip_timer = pygame.time.get_ticks()

    def move(self, dt):
        now = pygame.time.get_ticks()
        if now - self.flip_timer >= randint(1000, 1800):
            self.flip_timer = now
            self.direction = pygame.Vector2(choice([-1, 1]), choice([-1, 1])).normalize()
        super().move(dt)


EVOLUTION_MAP = {
    SeaLice: EvolvedSeaLice,
    SeaSnail: EvolvedSeaSnail,
    MantisShrimp: EvolvedMantisShrimp,
    Starfish: EvolvedStarfish,
}


def check_and_merge_enemies(enemy_sprites, all_sprites, player, merge_distance=90):
    enemies = list(enemy_sprites)
    used = set()

    for enemy in enemies:
        if enemy in used or getattr(enemy, 'is_evolved', False):
            continue
        base_type = type(enemy)
        if base_type not in EVOLUTION_MAP:
            continue

        group = [enemy]
        for other in enemies:
            if other is enemy or other in used or type(other) is not base_type:
                continue
            dist = pygame.Vector2(enemy.rect.center).distance_to(other.rect.center)
            if dist <= merge_distance:
                group.append(other)
                if len(group) == 4:
                    break

        if len(group) == 4:
            avg_x = sum(e.rect.centerx for e in group) / 4
            avg_y = sum(e.rect.centery for e in group) / 4
            for e in group:
                used.add(e)
                e.kill()
            evolved_class = EVOLUTION_MAP[base_type]
            evolved_class((avg_x, avg_y), (all_sprites, enemy_sprites), player)
