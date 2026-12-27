from settings import *
from player import Player
from sprites import *
from groups import AllSprites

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
                    
            #update
            self.player.update(dt)
            
            #draw
            self.display_surface.fill('black')
            self.all_sprites.draw(self.player.rect.center)
            pygame.display.update()
        
        pygame.quit()
            
    def setup(self):
        
        tmx_map = load_pygame('data/maps/ocean_map.tmx')
        
        #ground & decor
        for layer_name in ('ground', 'decor'):
            layer = tmx_map.get_layer_by_name(layer_name)
            for x, y, surf in layer.tiles():
                if surf:
                    Sprite(
                        (x * tmx_map.tilewidth, y * tmx_map.tileheight),
                        surf,
                        self.all_sprites,
                    )
        
        # obstacle layer
        obstacles_layer = tmx_map.get_layer_by_name('obstacles')
        for x, y, surf in obstacles_layer.tiles():
            if surf:
             CollisionSprite(
                 (x * tmx_map.tilewidth, y * tmx_map.tileheight),
                 surf,
                 (self.all_sprites, self.collision_sprites),
             )

        # object layer
        objects_layer = tmx_map.get_layer_by_name('objects')
        for obj in objects_layer:
            if obj.name == 'player_spawn':
             self.player = Player((obj.x, obj.y), self.all_sprites, self.collision_sprites)
                    
  
                    
        
if __name__ == '__main__':
    game = Game()
    game.run()