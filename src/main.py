#Goal is to create a decent tile based game using tkinter canvas and python
#Dungeon crawler game

class Entity:
    
    def __init__(self,name,x,y,max_hp,hp,attack,defence):
        
        self._name = name
        self._x = x
        self._y = y
        self._max_hp = max_hp
        self._hp = hp
        self._attack = attack
        self._defence = defence
        
    def take_damage(self,amount):
        damage = amount - self.defence
        self._hp -= damage
        
    def is_alive(self):
        return self.hp > 0
    
    def move_to(self,new_x,new_y):
        self._x = new_x
        self._y = new_y
        
class Enemy(Entity):

    def __init__(self, name, x, y, max_hp, hp, attack, defence,
                 enemy_type, aggro_range, xp_values):

        super().__init__(name, x, y, max_hp, hp, attack, defence)

        self._enemy_type = enemy_type
        self._aggro_range = aggro_range
        self._xp_values = xp_values
        
    def decide_next_step(self,px,py):
        #empty block for now
        return px,py
    
    def to_dict(self):
        #later used for string enemy data in form of dictionary
        pass
        
        
class Player(Entity):
    
    def __init__(self,name,x,y,max_hp,hp,attack,defence,score,inventory,equipped_weapon):
        
        super().__init__(name, x, y, max_hp, hp, attack, defence)
        
        self._score = score
        self._inventory = inventory
        self._equipped_weapon = equipped_weapon
        
        print(f"Name:{self._name},attack:{self._attack},defence:{self._defence},x={self._x},y={self._y},max_hp={self._max_hp},hp={self._hp},score:{self._score},inventory:{self._inventory},equipped_weapon:{self._equipped_weapon}")
        
    def heal(self,amount):
        self._hp += amount
        
        #inventory system yet to be implemented
        
    def add_item(self,item ,count):
        
        return item,count
    
    def use_item (self):
        
        pass
        
    def get_total_attack(self):
        pass
    
    def to_dict(self):
        #storing player data in dictionary format
        pass
    

Player("Ken",0,0,20,20,10,10,0,2,0)

        
        

    
    
    