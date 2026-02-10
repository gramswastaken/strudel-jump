import sys
import weakref
from pathlib import Path
import pygame
from enum import Enum
import numpy as np

from strudeljump.entities import Player
from strudeljump.level import Level
from strudeljump.camera import Camera


Rect = pygame.rect.Rect


class colors(Enum):
    WHITE = (255, 255, 255)


class Game:
    def __init__(self):
        pygame.init()
        self.width: int = 800
        self.height: int = 800
        self.screen = pygame.display.set_mode((self.width, self.height))
        self.clock = pygame.time.Clock()
        self.running: bool = True
        self.inMenu: bool = True

        # TODO: change this
        self.weak_self = weakref.proxy(self)
        self.camera = Camera(self.weak_self)
        self.player = Player(5, 5, Path())
        self.player.game_state = self.weak_self
        self.level = Level(self.player)
        self.level.game_state = self.weak_self
        # TODO: change this
        #
        self._dt: float = 0.1
        self.move_inputs: np.ndarray = np.array((0, 0))

    def _update(self) -> None:
        self.player.update()
        self.level.update()
        self.camera.update(player_rect=self.player.rect)

    def _render(self) -> None:
        self.screen.fill(colors.WHITE.value)
        self.level.show()
        self.player.show()

        # TODO: Here is where the menu would go

        pygame.display.update()
        self._dt = self.clock.tick(60) / 1000
        self._dt = max(0.001, min(0.1, self._dt))

    def _event_check(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit(0)

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    self.move_inputs[0] = 1
                if event.key == pygame.K_RIGHT:
                    self.move_inputs[1] = 1
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT:
                    self.move_inputs[0] = 0
                if event.key == pygame.K_RIGHT:
                    self.move_inputs[1] = 0

    def run(self):
        while self.running:
            if not self.inMenu:
                self._event_check()
            self._update()
            self._render()
