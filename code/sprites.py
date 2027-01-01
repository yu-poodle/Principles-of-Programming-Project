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
        
class Bullet(pygame.sprite.Sprite):
    def __init__(self, pos, direction, groups):
        super().__init__(groups)
        # draw a small white circle as the bullet
        picture = pygame.image.load(join('images', 'Shooting', 'Bullet.png')).convert_alpha()
        self.image = pygame.transform.scale_by(picture, 0.1)
        self.rect = self.image.get_frect(center=pos)

        self.direction = direction
        self.speed = 600      # pixels per second
        self.lifetime = 1     # seconds
        self.damage = 15

    def update(self, dt):
        self.rect.center += self.direction * self.speed * dt
        self.lifetime -= dt
        if self.lifetime <= 0:
            self.kill()       # remove the bullet
        
     