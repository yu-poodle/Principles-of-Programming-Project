import pygame
from os.path import join 
from os import walk

window_width , window_height = 1280,720
tile_size = 64
claw_offsets = {'down': (-27, 30), 'up': (25, -28), 'right': (28, 8), 'left': (-27, 10)}