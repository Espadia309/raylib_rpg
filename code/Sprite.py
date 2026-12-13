from pyray import *
from raylib import *

class Sprite():
    def __init__(self, pos, speed):
        self.pos = pos
        self.speed = speed
        self.direction = Vector2()

    def move(self, dt, bonus_speed = 1):
        self.pos.x += self.direction.x * self.speed * bonus_speed * dt 
        self.pos.y += self.direction.y * self.speed * bonus_speed * dt 
