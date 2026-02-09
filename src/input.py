# src/input.py
from dataclasses import dataclass


@dataclass(frozen=True)
class InputState:
    left: bool
    right: bool
    jump_pressed: bool
    fire_pressed: bool
    fire_held: bool
    pause_pressed: bool


class InputManager:
    def __init__(self) -> None:
        self._prev_fire = False

    def build(self, keyboard) -> InputState:
        # only implement what the menu needs for now (SPACE)
        fire_now = keyboard.space
        fire_pressed = fire_now and not self._prev_fire
        self._prev_fire = fire_now

        return InputState(
            left=keyboard.left,
            right=keyboard.right,
            jump_pressed=False,
            fire_pressed=fire_pressed,
            fire_held=fire_now,
            pause_pressed=False,
        )
