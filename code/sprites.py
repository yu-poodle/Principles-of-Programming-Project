from settings import *

class Sprite(pygame.sprite.Sprite):
    def __init__(self, pos, surf, groups, flat=False):
        super().__init__(groups)
        self.image = surf
        self.rect = surf.get_rect(topleft=pos)
        # This line makes it so that flat things are always drawn below the player
        self.y_sort = self.rect.top if flat else self.rect.bottom

class CollisionSprite(pygame.sprite.Sprite):
    def __init__(self, rect, groups):
        super().__init__(groups)
        self.rect = pygame.Rect(rect)
        self.hitbox = self.rect