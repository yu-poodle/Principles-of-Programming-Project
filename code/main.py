from settings import *
from player import Player
from sprites import *
from groups import AllSprites
from menu import Menu

from pytmx.util_pygame import load_pygame
from random import randint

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
        
        self.setup()
        
        #sprites

    def run(self):
        while self.running:
            #dt
            dt = self.clock.tick(60) / 1000
            
            #event loop
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    self.shoot()
                    
            #update
            self.all_sprites.update(dt)
            self.shoot_timer()
            
            
            #draw
            self.display_surface.fill('black')
            self.all_sprites.draw(self.player.rect.center)
            pygame.display.update()
        
        pygame.quit()
    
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
            start = self.player.rect.center + offset
            Bullet(start, difference.normalize(), self.all_sprites)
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
    game = Game()
    menu = Menu(game.display_surface)
    if menu.run() == 'play':
        game.run()
    else:
        pygame.quit()