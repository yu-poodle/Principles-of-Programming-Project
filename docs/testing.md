Traceback (most recent call last):
  File "/home/akarui/coding/python/Game_Project/code/main.py", line 40, in <module>
    test_object = Objects()
TypeError: Objects.__init__() missing 5 required positional arguments: 'x', 'y', 'width', 'height', and 'image'

first error in code 
simple one, fixed after assigning arguments in created objetcs


issue 2: code is working as intended ()


issue 3: pygame-ce 2.5.9 (SDL 2.32.10, Python 3.14.4)
Traceback (most recent call last):
  File "/home/akarui/coding/python/Game_Project/code/main.py", line 59, in <module>
    test_entity = Entity(400, 400, 100, 100, raw_image, speed=5)
  File "/home/akarui/coding/python/Game_Project/code/main.py", line 39, in __init__
    self.tileset = load_tileset(tileset, 16, 16)
                   ^^^^^^^^^^^^
NameError: name 'load_tileset' is not defined

                  ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/akarui/coding/python/Game_Project/code/player.py", line 6, in __init__
    self.image = pygame.image.load(join('..','images','0.png')).convert_alpha()
                 ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: No file '../images/0.png' found i

issue 4: directory issue


 <module>
    game = Game()
  File "/home/akarui/coding/python/Game_Project/code/main.py", line 25, in __init__
    CollisionSprite((x,y), (w,h), self.all_spirites)
                                  ^^^^^^^^^^^^^^^^^
AttributeError: 'Game' object has no attribute 'all_spirites'. Did you mean: 'all_sprites'?

issue 5: naming issue


issue 6,7, & 8:

❯ python -u "/home/akarui/coding/python/Game_Project/code/main.py"
pygame-ce 2.5.9 (SDL 2.32.10, Python 3.14.4)
Traceback (most recent call last):
  File "/home/akarui/coding/python/Game_Project/code/main.py", line 57, in <module>
    game = Game()
  File "/home/akarui/coding/python/Game_Project/code/main.py", line 22, in __init__
    self.setup()
    ~~~~~~~~~~^^
  File "/home/akarui/coding/python/Game_Project/code/main.py", line 50, in setup
    map = load_pygame('data/map/ocean_map.tmx')
  File "/home/akarui/coding/python/Game_Project/venv/lib/python3.14/site-packages/pytmx/util_pygame.py", line 183, in load_pygame
    return pytmx.TiledMap(filename, *args, **kwargs)
           ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/akarui/coding/python/Game_Project/venv/lib/python3.14/site-packages/pytmx/pytmx.py", line 549, in __init__
    self.parse_xml(ElementTree.parse(self.filename).getroot())
                   ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^
  File "/usr/lib/python3.14/xml/etree/ElementTree.py", line 1214, in parse
    tree.parse(source, parser)
    ~~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.14/xml/etree/ElementTree.py", line 566, in parse
    source = open(source, "rb")
FileNotFoundError: [Errno 2] No such file or directory: 'data/map/ocean_map.tmx'

Game_Project on  main [✘!?⇡] via 🐍 v3.14.4 (venv) 
❯ python -u "/home/akarui/coding/python/Game_Project/code/main.py"
pygame-ce 2.5.9 (SDL 2.32.10, Python 3.14.4)
Traceback (most recent call last):
  File "/home/akarui/coding/python/Game_Project/code/main.py", line 57, in <module>
    game = Game()
  File "/home/akarui/coding/python/Game_Project/code/main.py", line 22, in __init__
    self.setup()
    ~~~~~~~~~~^^
  File "/home/akarui/coding/python/Game_Project/code/main.py", line 50, in setup
    map = load_pygame('data/maps/ocean_map.tmx')
  File "/home/akarui/coding/python/Game_Project/venv/lib/python3.14/site-packages/pytmx/util_pygame.py", line 183, in load_pygame
    return pytmx.TiledMap(filename, *args, **kwargs)
           ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/akarui/coding/python/Game_Project/venv/lib/python3.14/site-packages/pytmx/pytmx.py", line 549, in __init__
    self.parse_xml(ElementTree.parse(self.filename).getroot())
    ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/akarui/coding/python/Game_Project/venv/lib/python3.14/site-packages/pytmx/pytmx.py", line 610, in parse_xml
    self.add_tileset(TiledTileset(self, subnode))
                     ~~~~~~~~~~~~^^^^^^^^^^^^^^^
  File "/home/akarui/coding/python/Game_Project/venv/lib/python3.14/site-packages/pytmx/pytmx.py", line 1208, in __init__
    self.parse_xml(node)
    ~~~~~~~~~~~~~~^^^^^^
  File "/home/akarui/coding/python/Game_Project/venv/lib/python3.14/site-packages/pytmx/pytmx.py", line 1236, in parse_xml
    raise Exception(
    ...<3 lines>...
    )
Exception: Cannot find tileset file ../tilesets/ocean.tsx from data/maps/ocean_map.tmx, should be at /home/akarui/coding/python/Game_Project/data/tilesets/ocean.tsx

Game_Project on  main [✘!?⇡] via 🐍 v3.14.4 (venv) 
❯ python -u "/home/akarui/coding/python/Game_Project/code/main.py"
pygame-ce 2.5.9 (SDL 2.32.10, Python 3.14.4)
<TiledMap: "data/maps/ocean_map.tmx">
Traceback (most recent call last):
  File "/home/akarui/coding/python/Game_Project/code/main.py", line 57, in <module>
    game = Game()
  File "/home/akarui/coding/python/Game_Project/code/main.py", line 25, in __init__
    self.player = Player((400,300),self.all_sprites, self.collision_sprites)
                  ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/akarui/coding/python/Game_Project/code/player.py", line 6, in __init__
    self.image = pygame.image.load('images/player/down/0.png').convert_alpha()
                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
pygame.error: cannot convert without pygame.display initialized

Game_Project on  main [✘!?⇡] via 🐍 v3.14.4 (venv) 
❯ python -u "/home/akarui/coding/python/Game_Project/code/main.py"
pygame-ce 2.5.9 (SDL 2.32.10, Python 3.14.4)
<TiledMap: "data/maps/ocean_map.tmx">


❯ python -u "/home/akarui/coding/python/Game_Project/code/main.py"
pygame-ce 2.5.9 (SDL 2.32.10, Python 3.14.4)
Traceback (most recent call last):
  File "/home/akarui/coding/python/Game_Project/code/main.py", line 78, in <module>
    game.run()
    ~~~~~~~~^^
  File "/home/akarui/coding/python/Game_Project/code/main.py", line 40, in run
    self.player.update(dt)
    ~~~~~~~~~~~~~~~~~~^^^^
  File "/home/akarui/coding/python/Game_Project/code/player.py", line 62, in update
    self.animate(dt)
    ~~~~~~~~~~~~^^^^
  File "/home/akarui/coding/python/Game_Project/code/player.py", line 57, in animate
    self.image = self.frames[self.state][int(self.frame_index) % len(self.frames[self.state])]
                 ^^^^^^^^^^^
issue 9:
movement related issue 