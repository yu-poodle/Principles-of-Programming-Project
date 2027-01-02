from settings import *
from player import Player
from sprites import *
from groups import AllSprites
from menu import Menu
from death_screen import DeathScreen
from enemies import SeaLice, SeaSnail, MantisShrimp, Starfish
from evolutions import check_and_merge_enemies
from powerups import PowerUpScreen

from pytmx.util_pygame import load_pygame
from random import randint, choice

class Game:
    
    def __init__(self):
        
        #setup
        pygame.init()
        self.display_surface = pygame.display.set_mode((window_width, window_height))
        pygame.display.set_caption("Pistol Shrimp")
        self.clock = pygame.time.Clock()
        self.running = True
        
        # shooting timer
        self.can_shoot = True
        self.shoot_time = 0        # when the last shot happened
        self.cooldown = 400        # wait time in milliseconds (1000 = 1 second)
        
        #sprite group setup
        self.all_sprites = AllSprites()
        self.collision_sprites = pygame.sprite.Group()
        self.bullet_sprites = pygame.sprite.Group()
        self.enemy_sprites = pygame.sprite.Group()
        self.exp_sprites = pygame.sprite.Group()

        # timer and spawning
        self.start_time = 0
        self.spawn_timer = 0
        self.spawn_interval = 2000
        self.enemy_types = [SeaLice, SeaSnail, MantisShrimp, Starfish]
        self.font = pygame.font.Font(None, 40)
        self.last_hit_time = 0
        self.score = 0
        self.high_score = self.load_high_score()

        # pause
        self.paused = False
        self.pause_rect = pygame.Rect(window_width - 120, 16, 100, 38)
        
        self.setup()
        
        #sprites

    def run(self):
        self.start_time = pygame.time.get_ticks()
        self.spawn_timer = self.start_time
        while self.running:
            #dt
            dt = self.clock.tick(60) / 1000
            
            #event loop
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return 'quit'
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if self.pause_rect.collidepoint(event.pos):
                        self.paused = not self.paused
                    elif not self.paused:
                        self.shoot()
                    
            #update
            if not self.paused:
                self.all_sprites.update(dt)
                self.shoot_timer()
                self.spawn_enemies()
                check_and_merge_enemies(self.enemy_sprites, self.all_sprites, self.player)
                self.check_collisions()
                if self.player.pending_powerup:
                    self.player.pending_powerup = False
                    pause_start = pygame.time.get_ticks()
                    if PowerUpScreen(self.display_surface).run(self.player, self) == 'quit':
                        return 'quit'
                    paused_ms = pygame.time.get_ticks() - pause_start
                    self.start_time += paused_ms
                    self.spawn_timer += paused_ms
                    self.last_hit_time = pygame.time.get_ticks()
                    self.clock.tick(60)
                if self.player.hp <= 0:
                    if self.score > self.high_score:
                        self.save_high_score(self.score)
                    return 'dead'
            
            
            #draw
            self.display_surface.fill('black')
            self.all_sprites.draw(self.player.rect.center)
            self.draw_health_bar()
            self.draw_exp_bar()
            self.draw_timer()
            self.draw_score()
            self.draw_pause_button()
            pygame.display.update()
        
        return 'quit'

    def draw_pause_button(self):
        label_text = "RESUME" if self.paused else "PAUSE"
        pygame.draw.rect(self.display_surface, (26, 77, 118), self.pause_rect, border_radius=8)
        pygame.draw.rect(self.display_surface, 'white', self.pause_rect, width=2, border_radius=8)
        label = pygame.font.Font(None, 28).render(label_text, True, 'white')
        self.display_surface.blit(label, label.get_rect(center=self.pause_rect.center))

        if self.paused:
            paused_text = pygame.font.Font(None, 72).render("PAUSED", True, 'white')
            self.display_surface.blit(paused_text, paused_text.get_rect(center=(window_width // 2, window_height // 2)))

    def spawn_enemies(self):
        now = pygame.time.get_ticks()
        elapsed = now - self.start_time
        minutes = elapsed / (60 * 1000)

        # Spawn faster over time: 2000ms down to 450ms floor
        current_interval = max(450, int(self.spawn_interval - minutes * 300))

        if now - self.spawn_timer >= current_interval:
            self.spawn_timer = now
            unlocked = min(1 + int(minutes), len(self.enemy_types))
            enemy_class = choice(self.enemy_types[:unlocked])

            side = choice(['left', 'right', 'top', 'bottom'])
            px, py = self.player.rect.center
            if side == 'left':
                pos = (px - window_width // 2 - 40, py + randint(-window_height // 2, window_height // 2))
            elif side == 'right':
                pos = (px + window_width // 2 + 40, py + randint(-window_height // 2, window_height // 2))
            elif side == 'top':
                pos = (px + randint(-window_width // 2, window_width // 2), py - window_height // 2 - 40)
            else:
                pos = (px + randint(-window_width // 2, window_width // 2), py + window_height // 2 + 40)

            enemy = enemy_class(pos, (self.all_sprites, self.enemy_sprites), self.player)
            # Scale enemy HP and speed with elapsed time
            enemy.max_hp = int(enemy.max_hp * (1 + minutes * 0.2))
            enemy.hp = enemy.max_hp
            enemy.speed = int(enemy.speed * min(1.5, 1 + minutes * 0.05))

    def check_collisions(self):
        for bullet in self.bullet_sprites:
            for enemy in self.enemy_sprites:
                if bullet.rect.colliderect(enemy.hitbox_rect):
                    enemy.take_damage(bullet.damage)
                    if enemy.hp <= 0:
                        self.drop_exp_orb(enemy)
                    bullet.kill()
                    break

        now = pygame.time.get_ticks()
        if now - self.last_hit_time >= 1000:
            minutes = (now - self.start_time) / (60 * 1000)
            damage = min(30, 10 + int(minutes * 2))
            for enemy in self.enemy_sprites:
                if self.player.hitbox_rect.colliderect(enemy.hitbox_rect):
                    self.player.take_damage(damage)
                    self.last_hit_time = now
                    break

    def drop_exp_orb(self, enemy):
        if isinstance(enemy, SeaSnail):
            amount, orb_type = 25, 3
        elif isinstance(enemy, MantisShrimp):
            amount, orb_type = 20, 2
        elif isinstance(enemy, Starfish):
            amount, orb_type = 15, 2
        else:
            amount, orb_type = 10, 1
        if getattr(enemy, 'is_evolved', False):
            amount = amount * 4 + 10
        self.score += amount
        ExpOrb(enemy.rect.center, (self.all_sprites, self.exp_sprites), self.player, amount, orb_type)

    def load_high_score(self):
        try:
            with open('highscore.txt', 'r') as f:
                return int(f.read().strip())
        except (FileNotFoundError, ValueError):
            return 0

    def save_high_score(self, score):
        with open('highscore.txt', 'w') as f:
            f.write(str(score))

    def draw_score(self):
        text = pygame.font.Font(None, 32).render(f"SCORE: {self.score}", True, 'white')
        self.display_surface.blit(text, text.get_rect(center=(window_width // 2, 62)))

    def draw_exp_bar(self):
        x, y, w, h = 20, 52, 200, 14
        ratio = self.player.exp / self.player.exp_to_next
        pygame.draw.rect(self.display_surface, (50, 50, 50), (x, y, w, h))
        pygame.draw.rect(self.display_surface, (80, 200, 255), (x, y, int(w * ratio), h))
        pygame.draw.rect(self.display_surface, 'white', (x, y, w, h), 2)

        lvl_text = pygame.font.Font(None, 26).render(f"LVL {self.player.level}", True, 'white')
        self.display_surface.blit(lvl_text, (x + w + 10, y - 3))

    def draw_timer(self):
        elapsed_sec = (pygame.time.get_ticks() - self.start_time) // 1000
        minutes = elapsed_sec // 60
        seconds = elapsed_sec % 60
        text = self.font.render(f"{minutes:02d}:{seconds:02d}", True, 'white')
        rect = text.get_rect(center=(window_width // 2, 30))
        self.display_surface.blit(text, rect)

    #top left healthbar logic 
    def draw_health_bar(self):
        x, y, w, h = 20, 20, 200, 24
        ratio = self.player.hp / self.player.max_hp
        pygame.draw.rect(self.display_surface, (50, 50, 50), (x, y, w, h))
        pygame.draw.rect(self.display_surface, (220, 60, 60), (x, y, int(w * ratio), h))
        pygame.draw.rect(self.display_surface, 'white', (x, y, w, h), 2)
    
    def shoot_timer(self):
        if not self.can_shoot:
            current_time = pygame.time.get_ticks()
            if current_time - self.shoot_time >= self.cooldown:
                self.can_shoot = True
    
    def shoot(self):
        offset = pygame.Vector2(claw_offsets[self.player.state])

        # the player is always in the middle of the screen
        claw_on_screen = pygame.Vector2(window_width / 2, window_height / 2) + offset
        difference = pygame.Vector2(pygame.mouse.get_pos()) - claw_on_screen

        if self.can_shoot and difference.length() > 0:
            if abs(difference.x) >= abs(difference.y):
                self.player.state = 'right' if difference.x > 0 else 'left'
            else:
                self.player.state = 'down' if difference.y > 0 else 'up'
            start = self.player.rect.center + offset
            bullet = Bullet(start, difference.normalize(), (self.all_sprites, self.bullet_sprites))
            bullet.damage = self.player.bullet_damage
            self.can_shoot = False
            self.shoot_time = pygame.time.get_ticks()
            
    def setup(self):
        tmx_map = load_pygame('data/maps/ocean_map.tmx')
        tw, th = tmx_map.tilewidth, tmx_map.tileheight

        # ground: baked into one surface so the game stays fast
        ground = pygame.Surface((tmx_map.width * tw, tmx_map.height * th)).convert()
        for x, y, surf in tmx_map.get_layer_by_name('Ground').tiles():
            ground.blit(surf, (x * tw, y * th))
        self.all_sprites.ground = ground

        # objects: what you see
        for obj in tmx_map.get_layer_by_name('Objects'):
            flat = obj.name in ('shell', 'star', 'bubbles')
            Sprite((obj.x, obj.y), obj.image, self.all_sprites, flat)

        # collisions: invisible hitboxes
        for obj in tmx_map.get_layer_by_name('Collisions'):
            CollisionSprite((obj.x, obj.y, obj.width, obj.height), self.collision_sprites)

        # entities
        for obj in tmx_map.get_layer_by_name('Entity'):
            if obj.name == 'player_spawn':
                self.player = Player((obj.x, obj.y), self.all_sprites, self.collision_sprites)
                    
        
if __name__ == '__main__':
    state = 'menu'
    pygame.init()
    display_surface = pygame.display.set_mode((window_width, window_height))
    pygame.display.set_caption("Pistol Shrimp")

    while state != 'quit':
        if state == 'menu':
            menu = Menu(display_surface)
            state = menu.run()
        elif state == 'play':
            game = Game()
            result = game.run()
            if result == 'dead':
                state = 'death'
            else:
                state = 'quit'
        elif state == 'death':
            death_screen = DeathScreen(display_surface)
            choice_result = death_screen.run()
            if choice_result == 'play_again':
                state = 'play'
            elif choice_result == 'home':
                state = 'menu'
            else:
                state = 'quit'

    pygame.quit()