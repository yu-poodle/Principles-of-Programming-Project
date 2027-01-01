from settings import *

class Player(pygame.sprite.Sprite):
    
    def __init__(self,pos,groups, collision_sprites):
        super().__init__(groups)
        self.load_images()
        self.state, self.frame_index = 'down', 0
        self.image = self.frames[self.state][0]
        self.rect = self.image.get_frect(center = pos)
        self.hitbox_rect = self.rect.inflate(-30, -50)
        
        #movement
        self.direction = pygame.Vector2()
        self.speed = 200
        self.collision_sprites = collision_sprites

        #hp
        self.max_hp = 100
        self.hp = self.max_hp

        #exp & level
        self.exp = 0
        self.level = 1
        self.max_level = 15
        self.exp_to_next = 50
        self.bullet_damage = 15
        self.pending_powerup = False

    def take_damage(self, amount):
        self.hp -= amount
        if self.hp <= 0:
            self.hp = 0

    def gain_exp(self, amount):
        if self.level >= self.max_level:
            return
        self.exp += amount
        while self.exp >= self.exp_to_next and self.level < self.max_level:
            self.exp -= self.exp_to_next
            self.level += 1
            self.exp_to_next = int(self.exp_to_next * 1.25) + 20
            if self.level in (5, 10, 15):
                self.pending_powerup = True
        if self.level >= self.max_level:
            self.exp = self.exp_to_next

    def load_images(self):
        sheet = pygame.image.load('images/player/Movement.png').convert_alpha()
        self.frames = {'down': [], 'up': [], 'right': [], 'left': []}
        rows = ['down', 'up', 'right', 'left']

        start_x, start_y = 335, 20
        frame_w, frame_h = 168, 180

        for row_index, state in enumerate(rows):
            for col_index in range(4):
                x = start_x + col_index * frame_w
                y = start_y + row_index * frame_h
                if state == 'down':
                    y = 0 #to fix offset bug in downwards movement of player
                frame = sheet.subsurface((x, y, frame_w, frame_h))
                frame = pygame.transform.scale(frame, (84, 90))
                self.frames[state].append(frame)
                                    
    def input(self):
        keys = pygame.key.get_pressed()
        self.direction.x = int(keys[pygame.K_RIGHT] or keys[pygame.K_d]) - int(keys[pygame.K_LEFT] or keys[pygame.K_a])
        self.direction.y = int(keys[pygame.K_DOWN] or keys[pygame.K_s]) - int(keys[pygame.K_UP] or keys[pygame.K_w])
        self.direction = self.direction.normalize() if self.direction else self.direction        

    def move (self,dt):
        self.hitbox_rect.x += self.direction.x * self.speed * dt
        self.collision('horizontal')
        self.hitbox_rect.y += self.direction.y * self.speed * dt
        self.collision('vertical')
        self.rect.center = self.hitbox_rect.center
    
    def collision(self,direction):
        for sprite in self.collision_sprites:
            if sprite.rect.colliderect(self.hitbox_rect):
                if direction == 'horizontal':
                    if self.direction.x > 0: self.hitbox_rect.right = sprite.rect.left
                    if self.direction.x < 0: self.hitbox_rect.left = sprite.rect.right 
                else:
                    if self.direction.y < 0: self.hitbox_rect.top = sprite.rect.bottom
                    if self.direction.y > 0: self.hitbox_rect.bottom = sprite.rect.top
    
    def animate (self, dt):
        # get state
        if self.direction.x != 0:
            self.state = 'right' if self.direction.x > 0 else 'left'
        elif self.direction.y != 0:
            self.state = 'down' if self.direction.y > 0 else 'up'

        # animate
        if self.direction.length() > 0:
            self.frame_index += 8 * dt
        else:
            self.frame_index = 0
        self.image = self.frames[self.state][int(self.frame_index) % len(self.frames[self.state])]
        
    def update(self,dt):
        self.input()
        self.move(dt)
        self.animate(dt)
    