# src/screens/play.py
from game import Game, Player, set_game, draw_status

class PlayScreen:
    def __init__(self, app) -> None:
        self.app = app
        self.game = Game(Player())
        set_game(self.game)
        self.paused = False  # pause added in Commit 6

    def update(self, input_state) -> None:
        # pause added in Commit 6; for now just run game
        if self.game.player.lives < 0:
            self.game.play_sound("over")
            from screens.game_over import GameOverScreen
            self.app.change_screen(GameOverScreen(self.app, self.game))
            return

        self.game.update(input_state)

    def draw(self) -> None:
        self.game.draw()
        draw_status()
