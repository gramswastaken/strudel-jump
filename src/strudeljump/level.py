from typing import TYPE_CHECKING
import numpy as np
from collections import deque
import random

from strudeljump.entities import (
    Player,
    Platform,
    MovingPlatform,
    StaticPlatform,
    BrokenPlatform,
)
from strudeljump.config import (
    platform_gen_buffer_pix as BUFFER_SIZE,
    platform_min_width as PLAT_MINWIDTH,
    platform_max_width as PLAT_MAXWIDTH,
)

if TYPE_CHECKING:
    from strudeljump.__main__ import Game
    # from strudeljump.camera import camera


class Level:
    def __init__(self, player: Player, platform_queue: deque = deque()):
        self.bounds: np.ndarray
        self.platforms = platform_queue
        self.game_state: Game | None = None
        self.player = player
        self.buffer_size = BUFFER_SIZE

    def init_base(self):
        assert self.game_state is not None
        base_platform = StaticPlatform(
            posx=self.game_state.width / 2,
            posy=self.game_state.height - 10,
            width=self.game_state.width - 10,
        )
        self.platforms.append(base_platform)

    def show(self):
        assert self.game_state is not None
        for platform in self.platforms:
            self.game_state.screen.blit(platform.img, self.game_state.camera.rect)

    def update(self):
        assert self.game_state is not None

        # create and delete platforms as necessary
        while (
            self.platforms[0].rect.y
            > self.game_state.camera.rect.y + self.game_state.height
        ):
            self.platforms.popleft()

        max_y: int = self.platforms[-1].rect.y
        while max_y > self.game_state.camera.rect.y - BUFFER_SIZE:
            self._add_platform_above()
            max_y: int = self.platforms[-1].rect.y

        # ya know if I favored division of responsibility
        # this would be in the player update function,
        # but then I'd be looping through the platforms twice
        for platform in self.platforms:
            if self.player.collision_check(platform) and self.player.velocity_y < 0.5:
                self.player.jump()

            # move the moving platforms
            if isinstance(platform, MovingPlatform):
                platform.move()

    def _add_platform_above(self):
        assert self.game_state is not None
        max_y = self.platforms[-1].rect.y
        plat_width = random.randint(PLAT_MINWIDTH, PLAT_MAXWIDTH)
        y = random.randint(max_y, self.game_state.camera.rect.y - BUFFER_SIZE)
        x = random.randint(
            int(10 + plat_width / 2), self.game_state.width - (10 + plat_width)
        )
        self._generate_platform(x, y, plat_width)

    def _generate_platform(self, x, y, width):
        cls = random.choices(
            (StaticPlatform, MovingPlatform, BrokenPlatform), weights=(10, 3, 1), k=1
        )[0]
        self.platforms.append(cls(posx=x, posy=y, width=width))
