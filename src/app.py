# src/app.py
from __future__ import annotations

from screens.menu import MenuScreen


class App:
    def __init__(self) -> None:
        self.screen = None

    @classmethod
    def create(cls) -> "App":
        app = cls()
        app.change_screen(MenuScreen(app))
        return app

    def change_screen(self, screen_obj) -> None:
        self.screen = screen_obj

    def update(self, input_state) -> None:
        self.screen.update(input_state)

    def draw(self) -> None:
        self.screen.draw()
