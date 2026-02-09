# src/main.py
import sys
import pygame, pgzero, pgzrun

from app import App
from input import InputManager

if sys.version_info < (3, 5):
    print("This game requires at least version 3.5 of Python. Please download it from www.python.org")
    sys.exit()

pgzero_version = [int(s) if s.isnumeric() else s for s in pgzero.__version__.split(".")]
if pgzero_version < [1, 2]:
    print(
        "This game requires at least version 1.2 of Pygame Zero. "
        f"You have version {pgzero.__version__}. Please upgrade using: pip3 install --upgrade pgzero"
    )
    sys.exit()

WIDTH = 800
HEIGHT = 480
TITLE = "Cavern"

try:
    pygame.mixer.quit()
    pygame.mixer.init(44100, -16, 2, 1024)
    music.play("theme")
    music.set_volume(0.3)
except:
    pass

app = App.create()
inputs = InputManager()

def update():
    input_state = inputs.build(keyboard)
    app.update(input_state)

def draw():
    app.draw()

pgzrun.go()
