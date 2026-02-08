from pathlib import Path

img_base = Path()
norm_plat_img_path = img_base / "normal_platform.png"
char_path = img_base / "chatacter.png"

platform_gen_buffer_pix: int = 800
platform_min_width = 10
platform_max_width = 100

player_jump_velocity = 5
player_max_horizontal_velocity = 10

gravity: float = 0.5
