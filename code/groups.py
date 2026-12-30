from settings import *

class AllSprites(pygame.sprite.Group):
    def __init__(self):
        super().__init__()
        self.display_surface = pygame.display.get_surface()
        self.offset = pygame.Vector2()
        self.ground = None
        
    def draw(self, target_pos):
        self.offset.x = -(target_pos[0] - window_width / 2)
        self.offset.y = -(target_pos[1] - window_height / 2)

        # floor first
        self.display_surface.blit(self.ground, self.offset)

        # then everything else, from top of the map to bottom
        for sprite in sorted(self, key=lambda s: getattr(s, 'y_sort', s.rect.bottom)):
            self.display_surface.blit(sprite.image, sprite.rect.topleft + self.offset)