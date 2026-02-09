# src/screens/menu.py
from game import Game, set_game

class MenuScreen:
    def __init__(self, app) -> None:
        self.app = app
        self.game = Game()     # no player, like original menu
        set_game(self.game)

    def update(self, input_state) -> None:
        if input_state.fire_pressed:
            from screens.play import PlayScreen
            self.app.change_screen(PlayScreen(self.app))
            return

        # original menu advanced the game timer in background
        self.game.update(None)

    def draw(self) -> None:
        self.game.draw()

        screen.blit("title", (0, 0))

        anim_frame = min(((self.game.timer + 40) % 160) // 4, 9)
        screen.blit("space" + str(anim_frame), (130, 280))
