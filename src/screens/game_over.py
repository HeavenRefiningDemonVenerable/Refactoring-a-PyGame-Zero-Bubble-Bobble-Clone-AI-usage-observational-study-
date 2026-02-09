# src/screens/game_over.py
from game import set_game, draw_status

class GameOverScreen:
    def __init__(self, app, game) -> None:
        self.app = app
        self.game = game      # keep same frozen game instance
        set_game(self.game)

    def update(self, input_state) -> None:
        if input_state.fire_pressed:
            from screens.menu import MenuScreen
            self.app.change_screen(MenuScreen(self.app))

    def draw(self) -> None:
        self.game.draw()
        draw_status()
        screen.blit("over", (0, 0))
