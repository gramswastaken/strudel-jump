from __future__ import annotations
from pathlib import Path
from typing_extensions import TYPE_CHECKING
from pygame import image, sprite, transform, rect

from strudeljump.config import (
    norm_plat_img_path,
    char_path,
    player_jump_velocity as JUMP_VELOCITY,
    player_max_horizontal_velocity as MAX_X_VELOCITY,
    gravity as GRAVITY,
)

if TYPE_CHECKING:
    from strudeljump.game import Game

Sprite = sprite.Sprite


class Platform(Sprite):
    def __init__(self, posx, posy, width, img_path: Path = norm_plat_img_path):
        Sprite.__init__(self)
        self.x = posx
        self.y = posy
        self.width = width
        self.game_state: Game | None = None
        self.img = image.load(img_path).convert()
        self.rect: rect.Rect = self.img.get_rect()

    def _move(self):
        self.rect.center = (self.x, self.y)

    def show(self):
        assert self.game_state is not None
        self.game_state.screen.blit(self.img, self.game_state.camera.rect)


class Player(Sprite):
    """Strudel"""

    def __init__(self, posx, posy, img_path=char_path):
        Sprite.__init__(self)
        self.x: int = posx
        self.y: int = posy
        self.velocity_x: float = 0.0
        self.velocity_y: float = 0.1
        self.jump_velocity: float = JUMP_VELOCITY

        self.img_l = image.load(img_path).convert()
        self.img_r = transform.flip(self.img_l, flip_x=True, flip_y=False)
        self.img = self.img_l
        self.rect: rect.Rect = self.img.get_rect()
        self.game_state: Game | None = None
        self._move()

    def collision_check(self, platform: Platform) -> bool:
        return platform.rect.colliderect(self.rect)

    def update(self):
        assert self.game_state is not None

        self.periodic_boundary_check()

        left: bool = self.game_state.move_inputs[0]
        right: bool = self.game_state.move_inputs[1]

        if self.velocity_x < MAX_X_VELOCITY:
            if left and right:
                ...
            elif left and not right:
                self.velocity_x -= 1
            elif right and not left:
                self.velocity_x += 1

        self.velocity_y += GRAVITY
        self.y += int(self.velocity_y)
        self.x += int(self.velocity_x)
        self._move()

    def _move(self):
        self.rect.center = (self.x, self.y)

    def jump(self, jump_velocity: float = JUMP_VELOCITY):
        self.velocity_y = -jump_velocity

    def periodic_boundary_check(self):
        assert self.game_state is not None
        if self.x < 0:
            self.x = self.game_state.width - 10
        if self.rect.x > self.game_state.width:
            self.x = 10

    def show(self):
        assert self.game_state is not None
        self.game_state.screen.blit(self.img, self.game_state.camera.rect)


class StaticPlatform(Platform):
    def __init__(self, posx, posy, width):
        super().__init__(posx, posy, width)


class MovingPlatform(Platform):
    def __init__(self, posx, posy, width):
        super().__init__(posx, posy, width)
        self.speed: int = 0
        self.direction: int = -1

    def move(self):
        assert self.game_state is not None
        self.x += self.speed * self.direction
        if (
            10 < self.x < 19
            or self.game_state.width - 10 < self.x < self.game_state.width
        ):
            self.direction *= -1
        self._move()


class BrokenPlatform(Platform):
    def __init__(self, posx, posy, width):
        super().__init__(posx, posy, width)
        self.broken: bool = False
