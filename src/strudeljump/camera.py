from __future__ import annotations
from typing_extensions import TYPE_CHECKING
import pygame

if TYPE_CHECKING:
    from strudeljump.game import Game

Rect = pygame.rect.Rect


# responsible for scrolling upwards with the player
class Camera:
    def __init__(self, game_state: Game) -> None:
        self.rect = Rect(0, 0, game_state.width, game_state.height)
        self.linear_interp = 5
        self.center = 5
        self.maxplayerheight = self.center

    def update(self, player_rect: Rect):
        if player_rect.y < self.maxplayerheight:
            self.maxplayerheight = player_rect.y

        speed = (
            (self.rect.y + self.center) - self.maxplayerheight
        ) / self.linear_interp

        self.rect.y -= speed
