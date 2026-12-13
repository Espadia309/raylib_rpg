from pyray import *
from raylib import *
from Player import Player

class Game():
    def __init__(self):
        init_window(1920, 1080, 'RPG')
        set_exit_key(KEY_ESCAPE)
        self.player = Player(Vector2())

    def run(self):
        while not window_should_close():
            dt = get_frame_time()
            self.player.update(dt)

            begin_drawing()
            clear_background(BLACK)
            self.player.draw()
            end_drawing()

        close_window()
            
