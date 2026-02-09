# src/screens/base.py
from __future__ import annotations
from typing import Protocol


class Screen(Protocol):
    def update(self, input_state) -> None: ...
    def draw(self) -> None: ...
