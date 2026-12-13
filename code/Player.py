from pyray import *
from raylib import *
from os.path import join
from Sprite import Sprite

SCALE = 10

class Player(Sprite):
    def __init__(self, pos):
        super().__init__(pos, 500)
        self.animations = {}
        for name in ('side', 'up', 'down'):
            frames = []
            for i in range(1, 10):
                tex = load_texture(join('assets', 'link_walk', f'{name}', f'{name}_{i}.png'))
                set_texture_filter(tex, TEXTURE_FILTER_POINT)
                frames.append(tex)
            self.animations[name] = frames
        self.animation_index = 0
        self.animation_speed = 10
        self.facing = 1
        self.state = 'side'
        self.is_sprint = False

    def update(self, dt):
        self.direction.x = int(is_key_down(KEY_RIGHT)) - int(is_key_down(KEY_LEFT))
        self.direction.y = int(is_key_down(KEY_DOWN)) - int(is_key_down(KEY_UP))
        self.is_sprint = is_key_down(KEY_LEFT_SHIFT)

        if self.direction.x != 0:
            self.facing = -self.direction.x
            self.state = 'side'
        elif self.direction.y != 0:
            if self.direction.y > 0:
                self.state = 'down' 
            else:
                self.state = 'up'

        if self.direction.x or self.direction.y:
            self.direction = vector2_normalize(self.direction)
            if self.is_sprint:
                self.animation_index += self.animation_speed*1.5 * dt
            else:
                self.animation_index += self.animation_speed * dt
        else:
            self.animation_index = 0
        if self.is_sprint:
            self.move(dt, 1.5)
        else:
            self.move(dt)

    def draw(self):
        if self.state == 'side':
            flip = self.facing
        else:
            flip = 1
        frames = self.animations[self.state]
        frame = frames[int(self.animation_index) % len(frames)]
        w, h = frame.width, frame.height
        source = Rectangle(0, 0, w * flip, h)
        dest = Rectangle(self.pos.x, self.pos.y, w * SCALE, h * SCALE)
        draw_texture_pro(frame, source, dest, Vector2(), 0, WHITE)


