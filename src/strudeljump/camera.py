import pygame
from typing_extensions import TYPE_CHECKING


if TYPE_CHECKING:
    from strudeljump.__main__ import Game

Rect = pygame.rect.Rect


class Camera:
    def __init__(self, game_state: Game) -> None:
        self.rect = Rect(0, 0, game_state.width, game_state.height)

    def update(self): ...
