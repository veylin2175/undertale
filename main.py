import json
import math
import textwrap
import time
import random
import ctypes
import os
from typing import List, Dict, Any

import pygame

# Initialize Pygame
pygame.init()
pygame.mixer.init()

user32 = ctypes.windll.user32

# Constants
SCREEN_WIDTH, SCREEN_HEIGHT = user32.GetSystemMetrics(0), user32.GetSystemMetrics(1)
FPS = 60

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (247, 250, 65)
ORANGE = (236, 116, 36)
DARK_GREEN = (53, 184, 78)
GOLD = (247, 251, 1)
GRAY = (216, 214, 217)
PINK = (230, 170, 193)

# Set up the screen
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Undertale")

# Player variables
player_speed = 5
player_size = (65, 100)
player_x, player_y = SCREEN_WIDTH // 2 - 32.5, SCREEN_HEIGHT // 2 - 50
name = "VEYLIN"
can_move = True
save_move = True
phone_move = True
can_monster_attack = True

heart_image = pygame.transform.scale(pygame.image.load("images/heart.png").convert_alpha(), (30, 30))
pygame.display.set_icon(heart_image)

# maps
maps = {
    "start": "locs/start_location.png",
    "flowey": "locs/flowey_location.png",
    "ruins1": "locs/ruins1.jpg",
    "ruins2": "locs/ruins2.png",
    "ruins3": "locs/ruins3.png",
    "ruins4": "locs/ruins4.png",
    "ruins5": "locs/ruins5.png",
    "ruins6": "locs/ruins6.png",
    "ruins7": "locs/ruins7.png",
    "ruins8": "locs/ruins8.png",
    "ruins9": "locs/ruins9.png",
    "ruins10": "locs/ruins10.png",
    "ruins11": "locs/ruins11.png",
    "ruins12": "locs/ruins12.png",
    "ruins13": "locs/ruins13.png",
    "ruins14": "locs/ruins14.png",
    "ruins15": "locs/ruins15.png",
    "ruins16": "locs/ruins16.png",
    "ruins17": "locs/ruins17.png",
    "ruins18": "locs/ruins18.png",
    "ruins19": "locs/ruins19.png",
    "ruins20": "locs/ruins20.png",
    "ruins21": "locs/ruins21.png",
    "ruins22": "locs/ruins22.png",
    "ruins23": "locs/ruins23.png",
    "ruins24": "locs/ruins24.png",
    "ruins25": "locs/ruins25.png",
    "ruins26": "locs/ruins26.png",
    "home1": "locs/home1.png",
    "home2": "locs/home2.png",
    "home3": "locs/home3.png",
    "home4": "locs/home4.png",
    "for_mirror": "locs/for_mirror.png",
    "home5": "locs/home5.png",
    "home5_night": "locs/home5_night.png",
    "home6": "locs/home6.png",
    "ruins27": "locs/ruins27.png",
    "ruins28": "locs/ruins28.png",
    "flowey_end": "locs/flowey_end.png",
}

# Player position after teleporting
player_tp_x, player_tp_y = 0, 0

# Enemies
enemies = {
    "flowey_world": "images/flowey_world.png",
    "kind_flowey": "images/kind_flowey.png",
    "cool_flowey": "images/cool_flowey.png",
    "uhm_flowey": "images/uhm_flowey.png",
    "mad_flowey": "images/mad_flowey.png",
    "evil_flowey": "images/evil_flowey.png",
    "omg_flowey": "images/omg_flowey.png",
    "died_flowey": "images/died_flowey.png",
    "dummy_world": "images/dummy_world.png",
    "dummy_battle": "images/dummy_battle.png",
    "toriel_talking_box": "images/toriel_talking_box.png",
    "froggit": "images/froggit.png",
    "froggit_dead": "images/froggit_dead.png",
    "froggit_scared": "images/froggit_scared.png",
    "whimsun": "images/whimsun.png",
    "moldsmal": "images/moldsmal.png",
    "napstablook_world": "images/napstablook_world.png",
    "napstabattle": "images/napstabattle.png",
    "opryatnoblook": "images/opryatnoblook.png",
    "vegetoid_world": "images/vegetoid_world.png",
    "vegetoid_battle": "images/vegetoid_battle.png",
    "migosp": "images/migosp.png",
    "toriel_boss": "images/toriel_boss.png",
    "flowey_end_img": "images/flowey_end_img.png",
    "flowey_laugh_end_1": "images/flowey_laugh_end_1.png",
    "flowey_laugh_end_2": "images/flowey_laugh_end_2.png",
    "flowey_laugh_end_3": "images/flowey_laugh_end_3.png",
}
flowey_pos = (3020, -640)

# Interaction range
interaction_range = 70

# Forbidden areas
forbidden_zones = [
    pygame.Rect(1326, 450, 1616, 1),
    pygame.Rect(1300, 99, 1, 320),
    pygame.Rect(1155, 50, 145, 1),
    pygame.Rect(1124, -1, 1, 20),
    pygame.Rect(174, -50, 950, 1),
    pygame.Rect(174, -50, 1, 70),
    pygame.Rect(0, 50, 145, 1),
    pygame.Rect(0, 99, 1, 500),
    pygame.Rect(0, 600, 70, 1),
    pygame.Rect(99, 628, 1, 72),
    pygame.Rect(99, 700, 50, 1),
    pygame.Rect(174, 728, 1, 72),
    pygame.Rect(174, 800, 100, 1),
    pygame.Rect(299, 828, 1, 72),
    pygame.Rect(299, 900, 700, 1),
    pygame.Rect(1000, 828, 1, 72),
    pygame.Rect(1025, 800, 100, 1),
    pygame.Rect(1125, 728, 1, 72),
    pygame.Rect(1150, 700, 2150, 1),
    pygame.Rect(3300, 499, 1, 201),
    pygame.Rect(3200, 450, 100, 1),
    pygame.Rect(3180, 145, 1, 280),
    pygame.Rect(2960, 194, 220, 1),
    pygame.Rect(2960, 145, 1, 280),

    pygame.Rect(2500, -1210, 1, 800),
    pygame.Rect(2500, -1212, 1120, 1),
    pygame.Rect(3620, -1210, 1, 800),
    pygame.Rect(2500, -315, 1120, 1),

    pygame.Rect(3003, -1608, 133, 1),
    pygame.Rect(3003, -1658, 1, 130),
    pygame.Rect(3135, -1658, 1, 130),
    pygame.Rect(2973, -1688, 1, 1),
    pygame.Rect(3165, -1688, 1, 1),
    pygame.Rect(2958, -1703, 1, 1),
    pygame.Rect(3180, -1703, 1, 1),
    pygame.Rect(2938, -1790, 1, 68),
    pygame.Rect(3200, -1790, 1, 68),
    pygame.Rect(2888, -1840, 1, 1),
    pygame.Rect(2918, -1810, 1, 1),
    pygame.Rect(3250, -1840, 1, 1),
    pygame.Rect(3220, -1810, 1, 1),
    pygame.Rect(2740, -1857, 135, 1),
    pygame.Rect(3270, -1857, 135, 1),
    pygame.Rect(2740, -2407, 1, 550),
    pygame.Rect(3397, -2407, 1, 550),
    pygame.Rect(2770, -2407, 1, 1),
    pygame.Rect(2740, -2450, 1, 1),
    pygame.Rect(2710, -2480, 1, 1),
    pygame.Rect(2670, -2660, 1, 150),
    pygame.Rect(3367, -2407, 1, 1),
    pygame.Rect(3397, -2437, 1, 1),
    pygame.Rect(3427, -2467, 1, 1),
    pygame.Rect(3457, -2497, 1, 1),
    pygame.Rect(3467, -2660, 1, 150),
    pygame.Rect(2695, -2720, 1, 1),
    pygame.Rect(2695, -2780, 315, 1),
    pygame.Rect(3430, -2720, 1, 1),
    pygame.Rect(3125, -2780, 315, 1),
    pygame.Rect(3020, -2850, 100, 1),
    pygame.Rect(2970, -2500, 200, 1),
    pygame.Rect(2875, -2643, 390, 1),
    pygame.Rect(3190, -2520, 1, 1),
    pygame.Rect(3240, -2570, 1, 1),
    pygame.Rect(3290, -2620, 1, 1),
    pygame.Rect(2950, -2520, 1, 1),
    pygame.Rect(2900, -2570, 1, 1),
    pygame.Rect(2850, -2620, 1, 1),

    pygame.Rect(2875, -3478, 460, 1),
    pygame.Rect(2675, -3910, 1, 500),
    pygame.Rect(2680, -3545, 130, 1),
    pygame.Rect(2835, -3510, 1, 1),
    pygame.Rect(2700, -3580, 1, 1),
    pygame.Rect(3380, -3530, 1, 1),
    pygame.Rect(3410, -3560, 1, 1),
    pygame.Rect(3350, -3500, 1, 1),
    pygame.Rect(3440, -3590, 1, 1),
    pygame.Rect(3465, -3910, 1, 500),
    pygame.Rect(3400, -3850, 100, 1),
    pygame.Rect(3340, -3900, 100, 1),
    pygame.Rect(3090, -4000, 500, 1),
    pygame.Rect(2680, -3940, 60, 1),
    pygame.Rect(2740, -4000, 180, 1),

    pygame.Rect(2940, -4610, 130, 1),
    pygame.Rect(2930, -4670, 1, 60),
    pygame.Rect(3080, -4670, 1, 60),
    pygame.Rect(3080, -4670, 1775, 1),
    pygame.Rect(4855, -4800, 1, 150),
    pygame.Rect(4855, -5140, 1, 150),
    pygame.Rect(2670, -5210, 2300, 1),
    pygame.Rect(2670, -5210, 1, 500),
    pygame.Rect(2670, -4670, 200, 1),
    pygame.Rect(3350, -5130, 100, 130),
    pygame.Rect(4140, -5130, 100, 130),
    pygame.Rect(3350, -4800, 100, 130),
    pygame.Rect(4140, -4800, 100, 130),

    pygame.Rect(5730, -5020, 1, 300),
    pygame.Rect(5730, -4800, 160, 1),
    pygame.Rect(5920, -4790, 1, 150),
    pygame.Rect(5920, -4740, 65, 1),
    pygame.Rect(5980, -4740, 1, 100),
    pygame.Rect(5980, -4670, 500, 1),
    pygame.Rect(6520, -4740, 100, 1),
    pygame.Rect(6600, -4800, 100, 1),
    pygame.Rect(6650, -5070, 1, 300),
    pygame.Rect(6590, -5070, 60, 1),
    pygame.Rect(6520, -5120, 60, 1),
    pygame.Rect(6330, -5200, 300, 1),
    pygame.Rect(5730, -5000, 130, 1),
    pygame.Rect(5860, -5060, 60, 1),
    pygame.Rect(5920, -5140, 60, 1),
    pygame.Rect(5980, -5200, 200, 1),
    pygame.Rect(6180, -5330, 100, 1),
    pygame.Rect(6180, -5330, 1, 50),
    pygame.Rect(6330, -5330, 1, 50),

    pygame.Rect(6180, -6000, 200, 1),
    pygame.Rect(6180, -6120, 1, 200),
    pygame.Rect(6330, -6120, 1, 200),
    pygame.Rect(5860, -6130, 300, 1),
    pygame.Rect(6330, -6130, 1800, 1),
    pygame.Rect(5850, -6600, 1, 500),
    pygame.Rect(5850, -6600, 1200, 1),
    pygame.Rect(7060, -6600, 1, 120),
    pygame.Rect(7060, -6480, 400, 1),
    pygame.Rect(7060, -6260, 1, 300),
    pygame.Rect(7060, -6260, 260, 1),
    pygame.Rect(7320, -6260, 1, 300),
    pygame.Rect(7460, -6480, 1, 140),
    pygame.Rect(7460, -6340, 530, 1),
    pygame.Rect(8000, -6400, 530, 1),
    pygame.Rect(8130, -6196, 1, 300),
    pygame.Rect(8130, -6196, 450, 1),
    pygame.Rect(8530, -6400, 1, 400),

    pygame.Rect(9470, -6530, 1, 400),
    pygame.Rect(9470, -6530, 300, 1),
    pygame.Rect(9470, -6330, 300, 1),
    pygame.Rect(9735, -6530, 1, 400),

    pygame.Rect(10720, -6530, 1, 400),
    pygame.Rect(10720, -6530, 130, 1),
    pygame.Rect(10720, -6330, 130, 1),
    pygame.Rect(10850, -6330, 1, 400),
    pygame.Rect(10850, -6600, 1, 70),
    pygame.Rect(10850, -6600, 8400, 1),
    pygame.Rect(10850, -6196, 8400, 1),
    pygame.Rect(18965, -6600, 1, 60),
    pygame.Rect(18965, -6330, 1, 60),
    pygame.Rect(18965, -6540, 200, 1),
    pygame.Rect(19100, -6540, 1, 200),
    pygame.Rect(18965, -6330, 200, 1),

    pygame.Rect(20000, -6530, 194, 1),
    pygame.Rect(20000, -6530, 1, 200),
    pygame.Rect(20000, -6330, 194, 1),
    pygame.Rect(20195, -6610, 260, 1),
    pygame.Rect(20600, -6610, 260, 1),
    pygame.Rect(20460, -6660, 260, 1),
    pygame.Rect(20190, -6330, 1, 1100),
    pygame.Rect(20870, -6610, 1, 1000),
    pygame.Rect(20870, -5610, 200, 1),
    pygame.Rect(20195, -5270, 800, 1),
    pygame.Rect(20870, -5405, 200, 1),
    pygame.Rect(20870, -5405, 1, 200),
    pygame.Rect(21070, -5620, 1, 200),

    pygame.Rect(20550, -7355, 63, 1),
    pygame.Rect(20613, -7355, 1, 200),
    pygame.Rect(20613, -7230, 200, 1),
    pygame.Rect(20750, -7355, 63, 1),
    pygame.Rect(20750, -7355, 1, 200),
    pygame.Rect(20550, -7810, 260, 1),
    pygame.Rect(20550, -7810, 1, 600),
    pygame.Rect(20810, -7810, 1, 600),

    pygame.Rect(22500, -5545, 1, 300),
    pygame.Rect(22500, -5545, 1250, 1),
    pygame.Rect(22505, -5345, 120, 1),
    pygame.Rect(22625, -5345, 1, 100),
    pygame.Rect(22625, -5280, 800, 1),
    pygame.Rect(23425, -5345, 1, 100),
    pygame.Rect(23425, -5345, 200, 1),
    pygame.Rect(23535, -5545, 1, 200),

    pygame.Rect(22635, -3760, 900, 1),
    pygame.Rect(22635, -3760, 1, 500),
    pygame.Rect(23475, -3760, 1, 500),
    pygame.Rect(22640, -3320, 900, 1),

    pygame.Rect(24500, -5540, 190, 1),
    pygame.Rect(24500, -5540, 1, 200),
    pygame.Rect(24500, -5340, 190, 1),
    pygame.Rect(24690, -5610, 1300, 1),
    pygame.Rect(25960, -5540, 150, 1),
    pygame.Rect(24690, -5335, 1, 200),
    pygame.Rect(24695, -5140, 1300, 1),
    pygame.Rect(25960, -5340, 150, 1),
    pygame.Rect(25960, -5340, 1, 200),
    pygame.Rect(26075, -5535, 1, 200),

    pygame.Rect(27500, -5540, 1, 200),
    pygame.Rect(27500, -5540, 1190, 1),
    pygame.Rect(27500, -5340, 790, 1),
    pygame.Rect(28690, -5540, 1, 300),
    pygame.Rect(28555, -4810, 800, 1),
    pygame.Rect(28760, -5290, 600, 1),
    pygame.Rect(29290, -4940, 200, 1),
    pygame.Rect(29290, -4940, 1, 200),
    pygame.Rect(29290, -5290, 1, 140),
    pygame.Rect(29290, -5150, 200, 1),
    pygame.Rect(29410, -5150, 1, 200),

    pygame.Rect(27640, -3750, 1190, 1),
    pygame.Rect(27640, -3750, 1, 200),
    pygame.Rect(27640, -3525, 590, 1),
    pygame.Rect(28290, -3520, 1, 500),
    pygame.Rect(28290, -3000, 1200, 1),
    pygame.Rect(28700, -3750, 1, 270),
    pygame.Rect(28700, -3480, 600, 1),
    pygame.Rect(29290, -3480, 1, 600),

    pygame.Rect(30500, -5150, 1, 500),
    pygame.Rect(30500, -5150, 260, 1),
    pygame.Rect(30760, -5290, 1, 140),
    pygame.Rect(30760, -5290, 1500, 1),
    pygame.Rect(30500, -4950, 260, 1),
    pygame.Rect(30760, -4950, 1, 400),
    pygame.Rect(30760, -4750, 1500, 1),
    pygame.Rect(31825, -5290, 130, 150),
    pygame.Rect(31825, -4880, 130, 150),
    pygame.Rect(32160, -5290, 1, 140),
    pygame.Rect(32160, -5150, 250, 1),
    pygame.Rect(32160, -4960, 1, 200),
    pygame.Rect(32160, -4960, 250, 1),
    pygame.Rect(32410, -5150, 1, 300),

    pygame.Rect(33500, -5160, 1, 300),
    pygame.Rect(33500, -5160, 1200, 1),
    pygame.Rect(33500, -4950, 250, 1),
    pygame.Rect(33755, -4950, 1, 200),
    pygame.Rect(33760, -4820, 550, 1),
    pygame.Rect(34295, -4953, 300, 1),
    pygame.Rect(34295, -4953, 1, 300),
    pygame.Rect(34560, -5260, 1, 300),

    pygame.Rect(35500, -5150, 1, 300),
    pygame.Rect(35500, -5150, 195, 1),
    pygame.Rect(35500, -4950, 195, 1),
    pygame.Rect(35695, -5300, 1, 150),
    pygame.Rect(35695, -5300, 300, 1),
    pygame.Rect(35970, -5300, 1, 150),
    pygame.Rect(35970, -5150, 120, 1),
    pygame.Rect(36095, -5300, 55, 1),
    pygame.Rect(36095, -5300, 1, 150),
    pygame.Rect(36155, -5400, 150, 1),
    pygame.Rect(36305, -5300, 60, 1),
    pygame.Rect(36370, -5300, 1, 140),
    pygame.Rect(36370, -5160, 200, 1),
    pygame.Rect(35695, -4950, 1, 140),
    pygame.Rect(35695, -4820, 300, 1),
    pygame.Rect(35970, -4950, 120, 1),
    pygame.Rect(35970, -4950, 1, 150),
    pygame.Rect(36095, -4950, 1, 150),
    pygame.Rect(36095, -4820, 300, 1),
    pygame.Rect(36370, -4950, 200, 1),
    pygame.Rect(36370, -4950, 1, 140),
    pygame.Rect(36570, -5160, 1, 200),

    pygame.Rect(37500, -5160, 1, 200),
    pygame.Rect(37500, -5160, 265, 1),
    pygame.Rect(37765, -5240, 1, 80),
    pygame.Rect(37765, -5240, 540, 1),
    pygame.Rect(38305, -5240, 1, 400),
    pygame.Rect(37500, -4950, 265, 1),
    pygame.Rect(37765, -4950, 1, 80),
    pygame.Rect(37765, -4885, 540, 1),

    pygame.Rect(37160, -5960, 140, 1),
    pygame.Rect(37160, -6160, 1, 200),
    pygame.Rect(37300, -6160, 1, 200),
    pygame.Rect(37030, -6160, 130, 1),
    pygame.Rect(37030, -6630, 2000, 1),
    pygame.Rect(37030, -6630, 1, 600),
    pygame.Rect(38700, -6630, 1, 120),
    pygame.Rect(37300, -6160, 1500, 1),
    pygame.Rect(38700, -6290, 240, 1),
    pygame.Rect(38700, -6290, 1, 200),
    pygame.Rect(38700, -6510, 3000, 1),
    pygame.Rect(40820, -6510, 1, 200),
    pygame.Rect(38940, -6220, 400, 1),
    pygame.Rect(39350, -6220, 1, 400),
    pygame.Rect(39350, -5830, 1500, 1),
    pygame.Rect(40820, -6090, 200, 1),
    pygame.Rect(40820, -6090, 1, 300),
    pygame.Rect(40820, -6310, 200, 1),
    pygame.Rect(40950, -6300, 1, 200),

    pygame.Rect(39350, -5470, 470, 1),
    pygame.Rect(39350, -5470, 1, 270),
    pygame.Rect(39820, -5470, 1, 270),
    pygame.Rect(39350, -5200, 470, 1),

    pygame.Rect(39950, -5470, 400, 1),
    pygame.Rect(39950, -5470, 1, 270),
    pygame.Rect(40350, -5470, 1, 270),
    pygame.Rect(39950, -5200, 400, 1),

    pygame.Rect(40490, -5470, 400, 1),
    pygame.Rect(40490, -5470, 1, 270),
    pygame.Rect(40890, -5470, 1, 270),
    pygame.Rect(40490, -5200, 400, 1),


    pygame.Rect(39350, -5080, 470, 1),
    pygame.Rect(39350, -5080, 1, 270),
    pygame.Rect(39820, -5080, 1, 270),
    pygame.Rect(39350, -4805, 470, 1),

    pygame.Rect(39950, -5080, 400, 1),
    pygame.Rect(39950, -5080, 1, 270),
    pygame.Rect(40350, -5080, 1, 270),
    pygame.Rect(39950, -4805, 400, 1),

    pygame.Rect(40490, -5080, 400, 1),
    pygame.Rect(40490, -5080, 1, 270),
    pygame.Rect(40890, -5080, 1, 270),
    pygame.Rect(40490, -4805, 400, 1),

    # Columns
    pygame.Rect(41980, -5990, 170, 1),
    pygame.Rect(42550, -6190, 170, 1),
    pygame.Rect(42580, -5665, 170, 1),
    pygame.Rect(46590, -4920, 170, 1),
    pygame.Rect(46875, -4565, 100, 1),
    pygame.Rect(46340, -4275, 100, 1),
    pygame.Rect(43955, -4435, 170, 1),
    pygame.Rect(44350, -4635, 170, 1),
    pygame.Rect(43745, -4975, 170, 1),
    pygame.Rect(44040, -6405, 100, 1),
    pygame.Rect(43870, -6860, 100, 1),
    pygame.Rect(44405, -7000, 100, 1),

    # Ruins 19-23
    pygame.Rect(41700, -6290, 125, 1),
    pygame.Rect(41700, -6290, 1, 200),
    pygame.Rect(41700, -6090, 125, 1),
    pygame.Rect(41830, -6430, 1000, 1),
    pygame.Rect(41830, -6430, 1, 145),
    pygame.Rect(42765, -6430, 1, 1000),
    pygame.Rect(41830, -6090, 1, 200),
    pygame.Rect(41830, -5890, 465, 1),
    pygame.Rect(42295, -5890, 1, 455),
    pygame.Rect(42295, -5430, 200, 1),
    pygame.Rect(42495, -5430, 1, 150),
    pygame.Rect(42635, -5430, 1, 150),
    pygame.Rect(42635, -5430, 150, 1),
    pygame.Rect(42500, -5300, 150, 1),

    pygame.Rect(46590, -5190, 500, 1),
    pygame.Rect(46590, -5190, 1, 470),
    pygame.Rect(47065, -5190, 1, 1100),
    pygame.Rect(46130, -4720, 460, 1),
    pygame.Rect(46130, -4720, 1, 200),
    pygame.Rect(46000, -4520, 130, 1),
    pygame.Rect(46000, -4520, 1, 210),
    pygame.Rect(46000, -4310, 130, 1),
    pygame.Rect(46130, -4310, 1, 140),
    pygame.Rect(46130, -4180, 935, 1),

    pygame.Rect(43735, -5280, 500, 1),
    pygame.Rect(43735, -5280, 1, 1100),
    pygame.Rect(44210, -5280, 1, 470),
    pygame.Rect(44210, -4810, 500, 1),
    pygame.Rect(44670, -4810, 1, 200),
    pygame.Rect(44670, -4610, 110, 1),
    pygame.Rect(44780, -4610, 1, 300),
    pygame.Rect(43735, -4275, 1000, 1),
    pygame.Rect(44670, -4405, 110, 1),
    pygame.Rect(44670, -4405, 1, 200),

    pygame.Rect(43755, -7165, 1000, 1),
    pygame.Rect(43755, -7165, 1, 1100),
    pygame.Rect(44700, -7165, 1, 130),
    pygame.Rect(44700, -7035, 110, 1),
    pygame.Rect(43755, -6145, 130, 1),
    pygame.Rect(43885, -6145, 1, 200),
    pygame.Rect(43885, -6015, 140, 1),
    pygame.Rect(44025, -6145, 200, 1),
    pygame.Rect(44025, -6145, 1, 200),
    pygame.Rect(44225, -6615, 500, 1),
    pygame.Rect(44225, -6615, 1, 600),
    pygame.Rect(44700, -6820, 110, 1),
    pygame.Rect(44700, -6820, 1, 300),
    pygame.Rect(44810, -7035, 1, 300),

    pygame.Rect(45215, -6050, 810, 1),
    pygame.Rect(45215, -6050, 1, 450),
    pygame.Rect(46025, -6050, 1, 450),
    pygame.Rect(45215, -5635, 810, 1),

    # Ruins 24-25
    pygame.Rect(45630, -7010, 130, 1),
    pygame.Rect(45630, -7010, 1, 250),
    pygame.Rect(45630, -6800, 130, 1),
    pygame.Rect(45760, -7075, 680, 1),
    pygame.Rect(45760, -6730, 2380, 1),
    pygame.Rect(46440, -7690, 1, 615),
    pygame.Rect(46440, -7690, 410, 1),
    pygame.Rect(46850, -7690, 1, 615),
    pygame.Rect(46850, -7075, 680, 1),
    pygame.Rect(47525, -7005, 250, 1),
    pygame.Rect(47775, -7145, 600, 1),
    pygame.Rect(47775, -7145, 1, 100),
    pygame.Rect(48320, -7140, 1, 300),
    pygame.Rect(47525, -6800, 800, 1),

    # Knife loc
    pygame.Rect(47685, -8065, 1, 220),
    pygame.Rect(47685, -8065, 1200, 1),
    pygame.Rect(47685, -7855, 420, 1),
    pygame.Rect(48665, -8065, 1, 220),
    pygame.Rect(48105, -7790, 160, 1),
    pygame.Rect(48245, -7855, 420, 1),

    # Ruins 26
    pygame.Rect(45775, -9760, 80, 1),
    pygame.Rect(45775, -9760, 1, 1100),
    pygame.Rect(45850, -9760, 1, 130),
    pygame.Rect(45850, -9630, 800, 1),
    pygame.Rect(46650, -9760, 1, 130),
    pygame.Rect(46650, -9760, 80, 1),
    pygame.Rect(46730, -9760, 1, 1100),
    pygame.Rect(45845, -8600, 1, 70),
    pygame.Rect(45775, -8600, 70, 1),
    pygame.Rect(45910, -8535, 1, 70),
    pygame.Rect(45915, -8465, 260, 1),
    pygame.Rect(46175, -8465, 1, 150),
    pygame.Rect(46180, -8340, 150, 1),
    pygame.Rect(46320, -8465, 260, 1),
    pygame.Rect(46320, -8465, 1, 150),
    pygame.Rect(46590, -8535, 70, 1),
    pygame.Rect(46660, -8600, 70, 1),
    pygame.Rect(46200, -8890, 100, 1),

    # Home 1
    pygame.Rect(45720, -11110, 115, 1),
    pygame.Rect(45720, -11110, 1, 300),
    pygame.Rect(45835, -11330, 100, 1),
    pygame.Rect(45835, -11330, 1, 220),
    pygame.Rect(45935, -11330, 30, 220),
    pygame.Rect(45935, -11100, 500, 1),
    pygame.Rect(46400, -11240, 30, 120),
    pygame.Rect(45960, -11370, 300, 1),
    pygame.Rect(46260, -11395, 300, 1),
    pygame.Rect(46490, -11360, 100, 1),
    pygame.Rect(46620, -11360, 1, 240),
    pygame.Rect(46620, -11120, 150, 1),
    pygame.Rect(46730, -11120, 1, 300),
    pygame.Rect(46610, -10850, 200, 1),
    pygame.Rect(46290, -10810, 310, 1),
    pygame.Rect(46160, -10750, 100, 1),
    pygame.Rect(45840, -10810, 310, 1),
    pygame.Rect(45720, -10850, 100, 1),

    # Home 2
    pygame.Rect(43850, -11560, 140, 1),
    pygame.Rect(43850, -11560, 1, 170),
    pygame.Rect(43990, -11560, 1, 170),
    pygame.Rect(43770, -11390, 80, 1),
    pygame.Rect(43770, -11390, 1, 540),
    pygame.Rect(43770, -10800, 900, 1),
    pygame.Rect(44720, -11040, 1, 200),
    pygame.Rect(44670, -10850, 50, 1),
    pygame.Rect(43990, -11390, 700, 1),
    pygame.Rect(44670, -11390, 1, 300),
    pygame.Rect(44190, -11340, 500, 1),
    pygame.Rect(44060, -11330, 120, 70),
    pygame.Rect(43870, -11010, 100, 1),
    pygame.Rect(44030, -11110, 50, 1),
    pygame.Rect(44200, -11040, 50, 20),
    pygame.Rect(43930, -11040, 270, 70),

    # Home 3
    pygame.Rect(43780, -12320, 700, 1),
    pygame.Rect(43780, -12320, 1, 300),
    pygame.Rect(44280, -12320, 1, 300),
    pygame.Rect(43780, -12050, 80, 1),
    pygame.Rect(44000, -12050, 400, 1),

    # Home 4
    pygame.Rect(47720, -11140, 2400, 1),
    pygame.Rect(47720, -11140, 1, 300),
    pygame.Rect(47720, -10870, 2400, 1),
    pygame.Rect(50000, -11140, 1, 300),
    pygame.Rect(48380, -11110, 130, 1),
    pygame.Rect(48740, -11110, 100, 1),
    pygame.Rect(49410, -11110, 70, 1),
    pygame.Rect(49950, -11110, 50, 1),

    # Home 5
    pygame.Rect(47870, -12260, 60, 1),
    pygame.Rect(47870, -12260, 1, 500),
    pygame.Rect(47970, -12290, 60, 1),
    pygame.Rect(47870, -11840, 400, 1),
    pygame.Rect(48050, -12260, 120, 1),
    pygame.Rect(48190, -12240, 160, 1),
    pygame.Rect(48310, -12240, 170, 120),
    pygame.Rect(48410, -11840, 60, 1),
    pygame.Rect(48450, -12120, 1, 240),
    pygame.Rect(48280, -11770, 160, 1),

    # Home 6
    pygame.Rect(49560, -12300, 260, 1),
    pygame.Rect(49560, -12300, 1, 160),
    pygame.Rect(49820, -12310, 200, 1),
    pygame.Rect(50000, -12310, 1, 600),
    pygame.Rect(49890, -11950, 150, 200),
    pygame.Rect(49490, -12140, 70, 1),
    pygame.Rect(49490, -12140, 1, 260),
    pygame.Rect(49490, -12030, 70, 1),
    pygame.Rect(49650, -11800, 300, 1),
    pygame.Rect(49490, -11800, 30, 1),
    pygame.Rect(49520, -11740, 160, 1),

    # Ruins 27
    pygame.Rect(49490, -9970, 2120, 1),
    pygame.Rect(49490, -9760, 2380, 1),
    pygame.Rect(51610, -10490, 1, 520),
    pygame.Rect(51870, -10490, 1, 730),
    pygame.Rect(51480, -10830, 600, 1),
    pygame.Rect(51480, -10830, 1, 70),
    pygame.Rect(51420, -10760, 1, 200),
    pygame.Rect(51420, -10560, 60, 1),
    pygame.Rect(51480, -10490, 130, 1),
    pygame.Rect(51990, -10830, 1, 70),
    pygame.Rect(52060, -10760, 1, 200),
    pygame.Rect(52000, -10560, 60, 1),
    pygame.Rect(51870, -10490, 130, 1),
    pygame.Rect(49250, -10150, 30, 1),
    pygame.Rect(49280, -10125, 30, 1),
    pygame.Rect(49310, -10100, 30, 1),
    pygame.Rect(49340, -10075, 30, 1),
    pygame.Rect(49370, -10050, 30, 1),
    pygame.Rect(49400, -10025, 30, 1),
    pygame.Rect(49430, -10000, 30, 1),
    pygame.Rect(49470, -9975, 30, 1),
    pygame.Rect(49250, -9950, 30, 1),
    pygame.Rect(49280, -9925, 30, 1),
    pygame.Rect(49310, -9900, 30, 1),
    pygame.Rect(49335, -9875, 30, 1),
    pygame.Rect(49360, -9850, 30, 1),
    pygame.Rect(49385, -9825, 30, 1),
    pygame.Rect(49415, -9800, 30, 1),
    pygame.Rect(49455, -9775, 30, 1),
    pygame.Rect(49250, -10090, 1, 400),

    # Ruins 28
    pygame.Rect(51690, -14980, 260, 1),
    pygame.Rect(51690, -14980, 1, 3430),
    pygame.Rect(51950, -14980, 1, 3430),
    pygame.Rect(51690, -11550, 60, 1),
    pygame.Rect(51760, -11490, 120, 1),
    pygame.Rect(51890, -11550, 60, 1),

    # Flowey End
    pygame.Rect(51370, -16820, 860, 1),
    pygame.Rect(51370, -16820, 1, 1170),
    pygame.Rect(52230, -16820, 1, 1170),
    pygame.Rect(51370, -15650, 860, 1),

    # The End
    pygame.Rect(100000, 100000, 10, 10),
]

# Teleportation areas
teleports = {
    "flowey": pygame.Rect(2960, 194, 220, 140),
    "ruins": pygame.Rect(3000, -1212, 140, 100),
    "ruins2": pygame.Rect(3020, -2850, 100, 20),
    "ruins3": pygame.Rect(2920, -4100, 100, 20),
    "ruins4": pygame.Rect(5000, -4940, 50, 100),
    "ruins5": pygame.Rect(6180, -5330, 100, 20),
    "ruins6": pygame.Rect(9700, -6485, 20, 100),
    "ruins7": pygame.Rect(19030, -6460, 20, 100),
    "toCandies": pygame.Rect(20500, -6640, 100, 20),
    "fromCandies": pygame.Rect(20650, -7250, 20, 100),
    "ruins8": pygame.Rect(21050, -5545, 20, 100),
    "fallsDown": pygame.Rect(23020, -5505, 20, 300),
    "fallsUp1": pygame.Rect(22770, -3760, 1, 10),
    "fallsUp2": pygame.Rect(23335, -3755, 1, 10),
    "ruins10": pygame.Rect(23525, -5485, 1, 100),
    "ruins11": pygame.Rect(26050, -5485, 1, 200),
    "flowers_down1": pygame.Rect(28300, -5290, 200, 570),
    "flowers_down2": pygame.Rect(28720, -5200, 1, 220),
    "flowers_down3": pygame.Rect(28920, -4980, 1, 160),
    "flowers_down4": pygame.Rect(29130, -5210, 50, 230),
    "flowers_down5": pygame.Rect(29200, -5170, 50, 1),
    "flowers_up": pygame.Rect(28000, -3740, 20, 1),
    "ruins12": pygame.Rect(29390, -5075, 1, 100),
    "ruins14": pygame.Rect(32390, -5100, 1, 100),
    "ruins15": pygame.Rect(34550, -5100, 1, 100),
    "toSpider": pygame.Rect(36550, -5090, 1, 100),
    "fromSpider": pygame.Rect(37500, -5085, 1, 100),
    "ruins16": pygame.Rect(36190, -5380, 100, 1),
    "ruins18_down1": pygame.Rect(39740, -6420, 1, 80),
    "ruins18_down2": pygame.Rect(40130, -6420, 1, 80),
    "ruins18_down3": pygame.Rect(40520, -6420, 1, 80),
    "ruins18_down4": pygame.Rect(39740, -5940, 1, 80),
    "ruins18_down5": pygame.Rect(40130, -5940, 1, 80),
    "ruins18_down6": pygame.Rect(40520, -5940, 1, 80),
    "ruins18_up1": pygame.Rect(39410, -5470, 100, 1),
    "ruins18_up2": pygame.Rect(40210, -5470, 100, 1),
    "ruins18_up3": pygame.Rect(40750, -5470, 100, 1),
    "ruins18_up4": pygame.Rect(39410, -5080, 100, 1),
    "ruins18_up5": pygame.Rect(40210, -5080, 100, 1),
    "ruins18_up6": pygame.Rect(40750, -5080, 100, 1),
    "ruins19": pygame.Rect(40935, -6235, 1, 100),
    "ruins20": pygame.Rect(42505, -5315, 100, 1),
    "ruins21": pygame.Rect(46005, -4445, 1, 100),
    "ruins22": pygame.Rect(43870, -5275, 100, 1),
    "from_central_room": pygame.Rect(45565, -6045, 100, 1),
    "at_blue_switch_1": pygame.Rect(46875, -4545, 70, 70),
    "at_blue_switch_2": pygame.Rect(46340, -4260, 110, 70),
    "at_red_switch_1": pygame.Rect(43950, -4470, 110, 70),
    "at_red_switch_2": pygame.Rect(44480, -4690, 70, 70),
    "at_green_switch_1": pygame.Rect(44050, -6340, 70, 70),
    "at_green_switch_2": pygame.Rect(44390, -7100, 110, 70),
    "ruins24": pygame.Rect(44800, -7010, 1, 150),
    "to_castle": pygame.Rect(48130, -7140, 100, 1),
    "from_castle": pygame.Rect(48105, -7800, 100, 1),
    "ruins25": pygame.Rect(46570, -7685, 150, 1),
    "ruins26": pygame.Rect(46190, -9620, 150, 1),
    "home12": pygame.Rect(45720, -11020, 1, 150),
    "home21": pygame.Rect(44710, -11040, 1, 150),
    "home23": pygame.Rect(43850, -11550, 150, 1),
    "home32": pygame.Rect(43860, -11990, 150, 1),
    "home14": pygame.Rect(46720, -11040, 1, 150),
    "home41": pygame.Rect(47720, -11070, 1, 150),
    "home45": pygame.Rect(48190, -11140, 100, 1),
    "home54": pygame.Rect(48280, -11780, 150, 1),
    "home46": pygame.Rect(48850, -11140, 100, 1),
    "home64": pygame.Rect(49520, -11750, 150, 1),
    "from_home": pygame.Rect(46390, -11200, 1, 50),
    "ruins27": pygame.Rect(51570, -10820, 150, 1),
    "ruins28": pygame.Rect(51750, -14970, 150, 1),
    "the_end": pygame.Rect(51720, -16770, 150, 1),
}

# Save areas
save_begins = False
save_action = 0
saved = False
info_state = False
completely_saved = False
save1 = (3035, -2500)

# Loading music
tracks = {
    "flowey": "music/flowey_theme.mp3",
    "fallen_down": "music/fallen_down.mp3",
    "ruins": "music/ruins_theme.mp3",
    "flowey_laugh": "music/flowey_laugh.mp3",
    "silence": "music/silence.mp3",
    "anticipation": "music/anticipation.mp3",
}

# Game states
running = True
main_menu = True
standard = False
choosing_action = False
battle_with_flowey = False
is_teleporting = False
save = False
dummy = False
froggit1 = False
phone = False
candies = False
but_noone_comes = False
froggit = False
whimsun = False
moldsmal = False
napstablook = False
vegetoid = False
toriel_boss = False

# Phone states
phone_action = 1
phone_menu = True
things_menu = False
statistics_menu = False
call_menu = False
call_menu_action = 1
is_calling = False
choose_thing = True
selected_item_index = 0
item_selected = False
action_index = 0
typing_text = ""
dialogue_completed = False
show_dialogue = False
dialogue_timer = 0
DIALOGUE_DISPLAY_TIME = 2.0
inventory_typing_text = ""
inventory_typing_progress = 0
inventory_typing_timer = 0
inventory_dialogue_completed = False
INVENTORY_TYPING_SPEED = 0.05
inventory_is_waiting = False
inventory_message_cooldown = 0
INVENTORY_MESSAGE_DISPLAY_TIME = 2.0
inventory_talk_start_time = 0

# Teleportation stats
teleport_start_time = None
teleport_delay = 1.5
fade = 255

# Battle variables
heart_pos = [SCREEN_WIDTH // 2 - 16, SCREEN_HEIGHT // 2 + 140]
heart_speed = 3
obstacles = []
flowey_bullet = pygame.transform.scale(pygame.image.load("images/flowey_bullet.png").convert_alpha(),
                                       (27 // 2, 53 // 2))
flowey_bullet_rotate = pygame.transform.rotate(flowey_bullet, 90)
battle_phase = 1
phase_counter = 1
wave_active = True
wave_start_time = 0
all_collide = False
flowey_end = None
flowey_pos_x, flowey_pos_y = 700, 250
dialogue_cloud = pygame.image.load("images/dialogue_cloud.png").convert_alpha()
toriel_soul = pygame.image.load("images/toriel_soul.png").convert_alpha()
toriel_froggit = pygame.image.load("images/toriel_froggit.png").convert_alpha()
toriel_battle_pos_x, toriel_battle_pos_y = 1600, 80
toriel_fire = pygame.image.load("images/toriel_fire.png").convert_alpha()
toriel_fire_x, toriel_fire_y = 1200, 250
damage_sprite = pygame.image.load("images/damage_sprite.png").convert_alpha()

monster_chosen = False
monster_attacking = 0

# Scale params
battle_scale = pygame.image.load("images/battle_scale.png").convert()
bar_start = 70
bar_end = 1500
bar_length = bar_end - bar_start
bar_y = 582
indicator_width = 13
indicator_height = 240
indicator_pos = bar_start
indicator_speed = bar_length / 2
hit_time = 0
target_half_width = 50
damage = 0
active_scale = True
blinking = False
blink_start_time = 0
blink_duration = 4
blink_state = True

# Variables for ruins 2, 3 & 4
door_ruins_2 = pygame.image.load("images/door_ruins_2.png").convert_alpha()
door_x, door_y = 2947, -4125
plate1 = False
plate2 = False
plate3 = False
plate4 = False
plate5 = False
plate6 = False
tumbler1 = False
tumbler2 = False
tumbler_ruins_2 = False
tapped_plate = pygame.image.load("images/tapped_plate.png").convert_alpha()
tapped_plate_by_player = pygame.image.load("images/tapped_plate_by_player.png").convert_alpha()
tumbler_ruins_2_img = pygame.image.load("images/tumbler_ruins_2.png").convert_alpha()
tumbler_img = pygame.image.load("images/tumbler.png").convert_alpha()
tumbler_img_rotate = pygame.transform.rotate(tumbler_img, 180)
spikes = pygame.image.load("images/spikes.png").convert_alpha()
spike = pygame.image.load("images/spike.png").convert_alpha()
dummy_pos = (6380, -5100)
column_image = pygame.image.load("images/column.png").convert_alpha()

# Variables for battles (main)
menu = True
action = 1
battle_with_dummy = False
dummy_action_1 = False
dummy_action_2 = False
dummy_mercy = False
dummy_index = 0
talking_dummy = 1
evaluate = False
talk = False
victory = False
dummy_hp = 20
weak_froggit_hp = 20
max_weak_froggit_hp = 20
victory_start_time = None
b = 0
event_result = None

# Ruins genocide and pacifist counters
ruins_genocide = 0
ruins_pacifist = 0
ruins_spawn_ticker = None
ruins_spawn_start = 20
ruins_spawn_mlt = 0
map_spawn_start_x = 20200

# Froggit battle variables
froggit_atk_11 = pygame.image.load("images/froggit_atk_11.png").convert_alpha()
froggit_atk_12 = pygame.image.load("images/froggit_atk_12.png").convert_alpha()
froggit_atk_21 = pygame.image.load("images/froggit_atk_21.png").convert_alpha()
froggit_atk_22 = pygame.image.load("images/froggit_atk_22.png").convert_alpha()
froggit_hp = 30
max_froggit_hp = 30
froggit_attacking = False
unlock_froggit_mercy = False
mercy_froggit_action = 1
run_away_from_froggit = False
done_mercy = False
froggit_things = False
froggit_things_action = 1
froggit_selected_thing = 1
froggit_thing_used = False
froggit_attack_flag = False
last_spawn_time = 0
spawn_interval = 3000
wave_count = 0
froggit_attack = 0
attack_chosen = False
froggit_atk_mes = [
    "(Сильно\nпокраснел.)\nКвак.."
]

# Whimsun battle variables
whimsun_hp = 10
max_whimsun_hp = 10
whimsun_atk = 5
whimsun_def = 0
battle_with_whimsun = False
whimsun_attacking = False
whimsun_action_1 = False
whimsun_action_2 = False
whimsun_things = False
whimsun_mercy = False
whimsun_end = None
talking_whimsun = 1
evaluate_whimsun = False
compliment_whimsun = False
threaten_whimsun = False
whimsun_complemented = False
whimsun_threaten = False
whimsun_threaten_and_complemented = False
run_away_from_whimsun = False
mercy_whimsun_action = 1
whimsun_attack = 0
whimsun_attack_1_timer = 0
whimsun_attack_1_duration = 0
whimsun_attack_1_spawn_timer = 0
whimsun_attack_1 = pygame.image.load("images/whimsun_atk_1.png").convert_alpha()
whimsun_attack_2 = pygame.image.load("images/whimsun_atk_2.png").convert_alpha()
whimsun_atk_mes = [
    "Я этого не\nвыдержу..."
]

# Moldsmal
moldsmal_hp = 50
max_moldsmal_hp = 50
moldsmal_atk = 4
moldsmal_def = 0
battle_with_moldsmal = False
moldsmal_attacking = False
moldsmal_action_1 = False
moldsmal_action_2 = False
moldsmal_things = False
moldsmal_mercy = False
moldsmal_end = None
talking_moldsmal = 1
evaluate_moldsmal = False
compliment_moldsmal = False
threaten_moldsmal = False
moldsmal_complemented = False
run_away_from_moldsmal = False
mercy_moldsmal_action = 1
moldsmal_attack = 0
moldsmal_attack_1_timer = 0
moldsmal_attack_1_duration = 0
moldsmal_attack_1_spawn_timer = 0
moldsmal_attack_2_timer = 0
moldsmal_attack_2_duration = 0
moldsmal_attack_2_spawn_timer = 0
moldsmal_attack_1 = pygame.image.load("images/moldsmal_atk_1.png").convert_alpha()
moldsmal_attack_2 = pygame.image.load("images/moldsmal_atk_2.png").convert_alpha()
moldsmal_atk_mes = [
    "Доносится аромат\nлаймового желатина."
]

soul_run_1 = pygame.image.load("images/soul_run_1.png").convert_alpha()
soul_run_2 = pygame.image.load("images/soul_run_2.png").convert_alpha()
soul_run_start_pos_x = 100
soul_run_start_pos_y = 560

# Text variables
current_message_index = 0
typing_text = ""
typing_progress = 0
typing_timer = 0
typing_speed = 0.02
message_display_time = 0.8
message_cooldown = 0
is_waiting = False
final_message_delay = 3.0
typing_sound = pygame.mixer.Sound('music/text.mp3')
fight_start = pygame.mixer.Sound('music/fight_start.mp3')
kill = pygame.mixer.Sound('music/slash.mp3')

flowey_mes_1 = [
    "* Приветик! Я ФЛАУИ.          \n* ЦВЕТОЧЕК по имени\n  ФЛАУИ!",
    "* Хм-м-м...",
    "* Впервые в ПОДЗЕМЕЛЬЕ, верно?",
    "* Чёрт возьми, ты наверняка\n  в растерянности.",
    "* Кто-то должен объяснить\n  тебе, что тут к чему!",
    "* Что ж, думаю, маленькому\n  старому мне придётся\n  сделать это.",
    "* Готов?          \n* Приступим!"
]
flowey_mes_2 = [
    "Видишь это сердечко?\nЭто твоя ДУША,\nблагодаря ей\nты живешь!",
    "Ты начинаешь с очень\nслабой ДУШОЙ, но ты\nможешь усилить её,\nповышая свой УР.",
    "Что такое УР?\nЭто УРОВЕНЬ РАДОСТИ,\nконечно же!",
    "Ты ведь хочешь\nповысить свой\nУРОВЕНЬ РАДОСТИ, да?",
    "Не переживай,\nя поделюсь своей!",
    "А вот и она,\nРАДОСТЬ совсем\nблизко...",
    "Маленькие белые...\nдружелюбные\nлепестки.",
    "Ты готов?",
    "Давай же!\nПрими как можно\nбольше!"
]
flowey_mes_3 = [
    "Ты идиот.",
    "В этом мире каждый\nсам за себя.\nУБИВАЙ или\nБУДЕШЬ УБИТ.",
    "И разве КТО-ТО\nсможет упустить\nтакую возможность,\nкак эта?!",
    "УМРИ."
]
flowey_mes_4 = [
    "Эй, дружище,\nты их все упустил.",
    "Давай попробуем\nещё раз, хорошо?"
]
flowey_mes_5 = [
    "Это что, шутка?\nУ тебя мозгов нет?\nБЕГИ. В. ЭТИ.\nЛЕПЕСТКИ!!!",
]
flowey_mes_6 = [
    "Ты в курсе того,\nчто здесь происходит,\nне так ли?",
    "Ты лишь хочешь\nсмотреть, как я\nстрадаю.",
    "УМРИ."
]
save_mes_1 = [
    "* (Тень от руин нависает над\n  вами, наполняя вас решимостью.)",
    "* (HP полностью восстановлены.)"
]
save_mes_2 = [
    "* (Игривое шуршание листвы\n  наполняет вас решимостью.)",
    "* (HP полностью восстановлены.)"
]
save_mes_3 = [
    "* (Понимая, что однажды мышь\n  сможет  покинуть свою нору\n  и взять сыр...)",
    "* (Вы наполняетесь решимостью.)"
]
save_mes_4 = [
    "* (Вид милого, аккуратного дома\n  в руинах придаёт игроку решимости.)"
]
dummy_mes_1 = [
    "* Вы говорите с МАНЕКЕНОМ.\n* ...",
    "* Кажется, он не расположен к\n  разговору.",
    "* ТОРИЭЛЬ выглядит такой\n  счастливой.",
    "* ВЫ ПОБЕДИЛИ!          \n* Вы получили 0 EXP и 0 М."
]
dummy_mes_2 = [
    "* Сердце из хлопка и глаз-кнопка.\n  Ты - зеница моего ока."
]
dummy_mes_3 = [
    "* МАНЕКЕН выглядит так, словно\n  собирается упасть.",
    "* МАНЕКЕН рассеянно стоит напротив."
]
dummy_mes_4 = [
    "* МАНЕКЕН устал от ваших\n  бесцельных действий."
]
dummy_defeated_mes = [
    "* ВЫ ПОБЕДИЛИ!                    \n* Вы получили 0 EXP и 0 М."
]
info_table_1 = [
    "* Лишь бесстрашные смогут продолжить.\n  Храбрецы, глупцы. И те, и те\n  не пойдут по середине."
]
info_table_2 = [
    "* 'Нажмите [Z], чтобы прочесть надпись!'"
]
info_table_3 = [
    "* Не сходите с пути."
]
info_table_4 = [
    "* Западная комната - это схема\n  восточной комнаты."
]
info_table_5 = [
    "* Три из четырёх серых камней\n  советуют тебе толкнуть их."
]
info_table_6 = [
    "* Вы что, не читали знак внизу?"
]
info_table_7 = [
    "* Пожалуйста, не ходите по листьям."
]
info_table_8 = [
    "* Паучья распродажа выпечки.\n* Все деньги, вырученные с продажи,\n  пойдут настоящим паукам."
]
info_table_9 = [
    "* Вы её пропустили?\n* Распродажа Паучьей Выпечки\n  вниз и направо.",
    "* Приходите поесть еды,\n  сделанной пауками, для пауков,\n  из пауков!"
]
info_table_10 = [
    "* Здесь лишь один переключатель."
]
info_table_11 = [
    "* Дальняя дверь не выход.",
    "* Она просто отмечает\n  поворот перспективы."
]
info_table_12 = [
    "* Если можете это прочесть,\n  нажмите на синий переключатель."
]
info_table_13 = [
    "* Если можете это прочесть,\n  нажмите на красный переключатель."
]
info_table_14 = [
    "* Если можете это прочесть,\n  нажмите на зелёный переключатель."
]
info_cheese = [
    "* Этот кусок сыра находится\n  здесь уже довольно давно.",
    "* Он прилип к столу..."
]
info_froggit_1 = [
    "* Ква, ква.\n* (Эх...)",
    "* (Мои друзья никогда не\n  слушают меня.)",
    "* (Всякий раз, когда я говорю,\n  они пропускают мои слова,\n  нажимая [V].)",
    "* (Верно........)\n* (Нажимая [V]...............)\n* (...........................)",
    "* (Ну, хоть ты меня слушаешь.)"
]
info_froggit_2 = [
    "* Ква, ква.\n* (Я слышал, \"F4\" может сделать\n  тебе \"полный экран\".)",
    "* (Но что означает \"F4\"?)\n* (\"Четыре Фроггита\"?)",
    "* (Я всегда видел максимум трёх\n  Фроггитов в этой комнате...)",
    "* (Это трудно, мягко говоря.)\n* Ква."
]
info_froggit_3_start = [
    "* Ква, ква.\n* (Слышал, ты довольно\n  милосерден для человека...)",
    "* (Конечно же, ты уже знаешь,\n  что монстров, с ЖЁЛТЫМИ\n  именами, ты можешь ПОЩАДИТЬ.)",
    "* (Что ты об этом думаешь?)"
]
info_froggit_3_useful = [
    "* (Это довольно полезно, да.)\n* (Помни, ПОЩАДА значит только\n  то, что ты не хочешь драться.)",
    "* (Возможно, когда-нибудь тебе\n  придётся пощадить, даже если\n  их имена не будут жёлтыми.)"
]
info_froggit_3_dump = [
    "* (Серьезно? Тогда, я скажу\n  всем моим друзьям сказать\n  их друзьям друзей...)",
    "* (Никогда не использовать\n  жёлтые имена.)\n* (Как насчёт такого?)"
]
info_froggit_3_stay = [
    "* (Хорошо, они всё равно будут\n  использовать жёлтые имена.)"
]
info_froggit_3_left = [
    "* (Хорошо, я дам им знать,\n  чтобы они не использовали\n  жёлтые имена.)"
]
info_froggit_3_again = [
    "* Ква, ква.\n* (Как поживаешь\n  без жёлтых имен?)"
]
info_froggit_3_super = [
    "* (Рад слышать.)\n* (Хотя, я не знаю, почему\n  ты не любишь жёлтый.)",
    "* (Тебе лучше надеяться, что\n  тебе не попадется\n  бананообразный монстр.)"
]
info_froggit_3_back = [
    "* (А? Довольно неудобно,\n  что твоё мнение вот так\n  изменилось.)",
    "* (С тех пор, как я сказал всем\n  не использовать жёлтые имена,\n  они выкинули свои.)",
    "* (Ну, в прошлом году\n  в моде были розовые\n  имена.)",
    "* (Думаю, где-нибудь в шкафах\n  у каждого они всё ещё\n  где-то остались...)",
    "* (Я попрошу всех посмотреть.)\n* (Но это в последний раз!)"
]
mini_froggit = [
    "* (В трещине от стены сидит\n  Фроггит размером от муравья...)",
    "* (Он машет вам.)"
]
froggit_defeated_mes = [
    "* ВЫ ПОБЕДИЛИ!                    \n* Вы получили 10 EXP и 20 М."
]
froggit_defeated_mes_main = [
    "* ВЫ ПОБЕДИЛИ!                    \n* Вы получили 3 EXP и 2 М."
]
froggit_mercy_mes_main = [
    "* ВЫ ПОБЕДИЛИ!                    \n* Вы получили 0 EXP и 2 М."
]
froggit_mes_1 = [
    "* ФРОГГИТ АТК 4 ЗЩТ 5",
    "* Жизнь сложна для этого врага."
]
froggit_mes_2 = [
    "* Фроггит не понял, что вы\n  сказали, но всё равно польщён."
]
froggit_mes_3 = [
    "* Фроггит не понял, что вы\n  сказали, но всё равно испугался."
]
candies_mes_1 = [
    "* Там написано 'Возьмите одну'.",
]
candies_mes_2 = [
    "* Вы взяли конфету.\n* (Нажмите [C], чтобы открыть меню."
]
candies_mes_3 = [
    "* Вы решили не брать"
]
candies_mes_4 = [
    "* Вы снова взяли конфету.\n* Как отвратительно."
]
candies_mes_5 = [
    "* Вы взяли еще одну.\n* Вы чувствуете себя\n  последней сволочью на земле..."
]
candies_mes_6 = [
    "* Вы хватает слишком много\n  слишком быстро.\n* Конфеты вываливаются на пол."
]
whimsun_defeated_mes = [
    "* ВЫ ПОБЕДИЛИ!                    \n* Вы получили 2 EXP и 2 М."
]
whimsun_mes_1 = [
    "* ВИМСАН АТК 5 ЗЩТ 0",
    "* Этот монстр слишком\n  чувствителен для сражения...."
]
whimsun_mes_2 = [
    "* На середине вашего первого\n  слова вимсан заливается слезами и убегает."
]
whimsun_mes_3 = [
    "* Вы поднимаете руки и шевелите\n  пальцами. Вимсан сходит с ума!"
]
whimsun_mercy_mes_complemented = [
    "* ВЫ ПОБЕДИЛИ!                    \n* Вы получили 0 EXP и 0 М."
]
whimsun_mercy_mes_main = [
    "* ВЫ ПОБЕДИЛИ!                    \n* Вы получили 0 EXP и 0 М."
]
whimsun_mercy_mes_threaten = [
    "* ВЫ ПОБЕДИЛИ!                    \n* Вы получили 0 EXP и 2 М."
]
moldsmal_defeated_mes = [
    "* ВЫ ПОБЕДИЛИ!                    \n* Вы получили 3 EXP и 3 М."
]
moldsmal_mes_1 = [
    "* Стереотипный: Соблазнительно\n  привлекателен, но без мозгов..."
]
moldsmal_mes_2 = [
    "* Вы неподвижно лежите с молдсмолом.\n  Вам кажется, что вы понимаете мир\n  немного лучше."
]
moldsmal_mes_3 = [
    "* Вы покачиваете бёдрами. Молдсмол\n  покачивается в ответ.\n  Какое осмысленное общение!"
]
moldsmal_mercy_mes_complemented = [
    "* ВЫ ПОБЕДИЛИ!                    \n* Вы получили 0 EXP и 3 М."
]
moldsmal_mercy_mes_main = [
    "* ВЫ ПОБЕДИЛИ!                    \n* Вы получили 0 EXP и 0 М."
]
toriel_call_mes_1 = [
    "* Звонок...",
    "* Алло?\n* Это ТОРИЭЛЬ.",
    "* Просто хотела\n  спросить...\n* Что тебе больше по душе?",
    "* Корица или ириски?"
]
toriel_call_mes_2 = [
    "                    ",
    "* Ох, понятно.\n* Большое тебе спасибо!",
    "* Щелчок..."
]
toriel_call_mes_toffee = [
    "* Звонок...",
    "* Алло?",
    "* Это ТОРИЭЛЬ.",
    "* Ты же не любишь\n  корицу, да?",
    "* Я знаю твои\n  предпочтения, но...",
    "* Будешь ли ты воротить\n  нос, если обнаружишь\n  это на своей тарелке?",
    "* Хорошо-хорошо.\n* Я понимаю.",
    "* В любом случае,\n  спасибо за терпение.",
    "* Щелчок..."
]
toriel_call_mes_cinnamon = [
    "* Звонок...",
    "* Алло?",
    "* Это ТОРИЭЛЬ.",
    "* Ты же не любишь\n  ириски, да?",
    "* Я знаю твои\n  предпочтения, но...",
    "* Будешь ли ты воротить\n  нос, если обнаружишь\n  это на своей тарелке?",
    "* Хорошо-хорошо.\n* Я понимаю.",
    "* В любом случае,\n  спасибо за терпение.",
    "* Щелчок..."
]
toriel_call_mes_3 = [
    "* Звонок...",
    "* Алло?",
    "* У тебя ведь нет\n  ни на что аллергии?",
    "* Хах?\n* Почему я спрашиваю?",
    "* Без причины...\n* Просто так.",
    "* Щелчок."
]
napstablook_mes_1 = [
    "* хр-р-р-р-р-р-р...\n* хр-р-р-р-р-р-...",
    "* хр-р-р-р-р...\n* (он уже ушел?)\n* хр-р-р-р-р-р-р...",
    "* (Призрак продолжает\n  повторять 'хр-р' вслух,\n  делая вид, что спит.)",
    "* Подвинуть его силой?"
]
napstablook_defeated_mes = [
    "* ВЫ ПОБЕДИЛИ!                    \n* Вы потеряли 1 EXP."
]
napstablook_ghost_mes = [
    "                           ",
    "Эм-м... Ты же\nзнаешь,что не\nможешь убивать\nпризраков, верно?",
    "Мы вроде бестелесны\nи все такое...",
    "Я просто уменьшал\nсвои HP потому\nчто не хотел\nпоказаться грубым.",
    "Прости...\nЯ сделал\nтолько хуже.",
    "Притворившись,\nчто ты побил меня.",
    "ооооооооо",
]
napstablook_mes_mercy = [
    "* ВЫ ПОБЕДИЛИ!                    \n* Вы получили 0 EXP и 0 М."
]
napstablook_mes_check = [
    "* НАПСТАБЛУК - АТК 10 ЗЩТ 10\n* Кажется, этот монстр\n  совсем не понимает шуток..."
]
napstablook_mes_support_1 = [
    "* Вы настойчиво улыбнулись Напстаблуку."
]
napstablook_mes_support_2 = [
    "* Вы рассказали Напстаблуку шутку."
]
napstablook_mes_support_3 = [
    "* Напстаблук хочет кое-что показать вам."
]
napstablook_pacifist_mes = [
    "* обычно я прихожу в РУИНЫ,\n  потому что здесь никого нет.",
    "* но сегодня я встретил\n  кое-кого славного...",
    "* ...",
    "* ох, я опять говорю несвязно",
    "* я уйду с твоего пути."
]
napstablook_mes_check_cloud = [
    "Ох, я ПРАВДА\nвеселый"
]
napstablook_mes_flirt_cloud = [
    "Я просто\nотягощаю тебя."
]
napstablook_mes_threaten_cloud = [
    "Давай, валяй."
]
vegetoid_defeated_mes = [
    "* ВЫ ПОБЕДИЛИ!                    \n* Вы получили 6 EXP и 1 М."
]
vegetoid_mes_check = [
    "* Размер порции: 1 монстр,\n  не контролируется USDA"
]
vegetoid_mes_mercy = [
    "* ВЫ ПОБЕДИЛИ!                    \n* Вы получили 0 EXP и 4 М."
]
migosp_mes_check = [
    "* Он выглядит злым, но\n  он просто не с той толпой..."
]

# Froggit variables
battle_with_froggit = False
toriel_coming = False
froggit_defied = False
froggit_mercy = False
froggit_action_1 = False
froggit_action_2 = False
evaluate_froggit = False
compliment_froggit = False
threaten_froggit = False
talking_froggit = 1
froggit_end = None
froggit_battle_pos_x, froggit_battle_pos_y = 580, 265
froggit_map_image = pygame.image.load("images/froggit_map.png").convert_alpha()
froggit_map_mes = [
    "* Ква, ква.\n* (Прошу прощения, человек.)",
    "* (У меня есть совет для тебя\n  насчёт битв с монстрами.)",
    "* (Если ДЕЙСТВУЕШЬ особым образом\n  или СРАЖАЕШЬСЯ до момента,\n  когда почти победил...)",
    "* (Они могут больше не захотеть\n  сражаться с тобой.)",
    "* (Если монстр не захочет\n  сражаться с тобой,\n  пожалуйста...)",
    "* (Используй ПОЩАДУ, человек.)\n* Ква."
]

# Candy
candy_pos = (20650, -7670)
take_candies = False
candies_action = 0
is_taken = False
not_taken = False
crashed_candies = pygame.image.load("images/crashed_candies.png").convert_alpha()

# Stone map
stone = pygame.image.load("images/stone.png").convert_alpha()
opened_spike = pygame.image.load("images/opened_spike.png").convert_alpha()
stone_map_x, stone_map_y = 25100, -5350

toriel_calls_counter = 0
toffee_or_cinnamon = False
toffee_or_cinnamon_action = 1
toffee_or_cinnamon_choice = 0

# Heaps map
heap = pygame.image.load("images/hole.png").convert_alpha()
heaps = {
    "heap1": False,
    "heap2": False,
    "heap3": False,
    "heap4": False,
    "heap5": False,
    "heap6": False,
    "heap7": False,
    "heap8": False,
    "heap9": False,
    "heap10": False,
    "heap11": False,
    "heap12": False,
    "heap13": False,
    "heap14": False,
    "heap15": False,
    "heap16": False,
    "heap17": False,
    "heap18": False,
    "heap19": False,
    "heap20": False,
    "heap21": False,
    "heap22": False,
    "heap23": False,
    "heap24": False,
    "heap25": False,
    "heap26": False,
}

# Ruins 14
spikes_ruins_14 = pygame.image.load("images/spikes_ruins_14.png").convert_alpha()
ruins_14_flag = True
stone_map_x_14_1, stone_map_y_14_1 = 31160, -5160
stone_map_x_14_2, stone_map_y_14_2 = 31095, -5030
stone_map_x_14_3, stone_map_y_14_3 = 31230, -4895
stone_14_3_move = 1
stone_mes_1 = [
    "* ВОУ-ВОУ, приятель, ПАЛЕХЧЕ!\n  С чего ты взял, что можешь\n  толкать меня?",
    "* М?\n  Так ты ПРОСИШЬ меня\n  подвинуться?",
    "* Хорошо, только для тебя,\n  тыковка."
]
stone_mes_2 = [
    "* М?\n  Ты хочешь, чтобы я\n  подвинулся дальше?",
    "* Ладненько, как насчет этого?"
]
stone_mes_3 = [
    "* М?\n  Не в ту сторону?",
    "* Ладно, ладно, я понял."
]
stone_mes_4 = [
    "* М?\n  Так мне там ОСТАТЬСЯ надо было?",
    "* Ох, ты реально заставил\n  меня попотеть."
]
stone_moving = False

# napstablook
napstablook_hp = 88
max_napstablook_hp = 88
napstablook_atk = 5
napstablook_def = 4
napstablook_ended = False
napstablook_choice = False
napstablook_choice_action = 1
napstablook_attacking = False
battle_with_napstablook = False
napstablook_action_1 = False
napstablook_action_2 = False
napstablook_things = False
napstablook_mercy = False
napstablook_end = None
true_victory = False
napstablook_dead = False
napstablook_supported = False
mercy_napstablook_action = 1
support_napstablook = False
threaten_napstablook = False
flirt_napstablook = False
check_napstablook = False
talking_napstablook = 1
napstablook_checked = False
napstablook_flirted = False
napstablook_threaten = False
napstablook_attack_counter = 0
napstablook_support_counter = 0
napstablook_attack_3_timer = 0
napstablook_attack_3_duration = 0
napstablook_mercy_end = False
napst_vert_atk_1 = pygame.image.load("images/napst_vert_atk_1.png").convert_alpha()
napst_vert_atk_2 = pygame.image.load("images/napst_vert_atk_2.png").convert_alpha()
napst_horiz_atk_1 = pygame.image.load("images/napst_horiz_atk_1.png").convert_alpha()
napst_horiz_atk_2 = pygame.image.load("images/napst_horiz_atk_2.png").convert_alpha()
napst_atk_3 = pygame.image.load("images/napst_atk_3.png").convert_alpha()
napst_atk_4 = pygame.image.load("images/napst_atk_4.png").convert_alpha()
napstablook_attack = 0
napstablook_attack_1_spawn_timer = 0
napstablook_attack_1_timer = 0
napstablook_attack_1_duration = 0
napstablook_attack_2_spawn_timer = 0
napstablook_attack_2_timer = 0
napstablook_attack_2_duration = 0
after_opryatnoblook = False
support_after_threaten = 0
threaten_after_opryatnoblook = False
threaten_before_opryatnoblook = False
napstablook_intensive_attack = False
napstablook_attack_1_intensity = 0
napstablook_attack_2_intensity = 0

# Spider
spider_shop1 = False
spider_shop2 = False
spider_shop_choice = 1
not_enough_money = False
not_enough_space = False
spider_bought_1 = False
spider_bought_2 = False

# Ruins 18
toriel_call_ruins18 = False
call_ruins_18 = [
    "* Дзынь...",
    "* Aлло?",
    "* Я только что поняла,\n  что я довольно давно\n  не проводила уборку.",
    "* Я не ожидала, что так скоро\n  у меня будет компания.",
    "* Тут и там наверняка\n  валяется много вещей.",
    "* Ты можешь подбирать\n  их, но не бери с собой\n  больше, чем тебе нужно.",
    "* Однажды ты можешь\n  увидеть что-то, что\n  тебе правда понравится.",
    "* Ты захочешь оставить\n  для этого место\n  в своих карманах.",
    "*Щёлк...",
]
heaps2 = {
    "heap1": False,
    "heap2": False,
    "heap3": False,
    "heap4": False,
    "heap5": False,
    "heap6": False,
}
ribbon = pygame.image.load("images/ribbon.png").convert_alpha()
ribbon_taken = False
ribbon_visible = True
napst_ruins_18 = pygame.image.load("images/napst_ruins18.png").convert_alpha()
napst_ruins18_visible = True
napst_ruins18_start = False
napst_ruins18_dialogue = [
    "* я упал в дыру...",
    "* теперь я не могу подняться...",
    "* иди без меня",
    "* постой, призраки могут летать,\n  не так ли...",
    "* ох ладно..."
]
tumbler_ruins_18 = False
tumbler_ruins18_img = pygame.image.load("images/tumbler_ruins18.png").convert_alpha()

# Vegetoid
vegetoid_hp = 72
max_vegetoid_hp = 72
vegetoid_atk = 6
vegetoid_def = 6
vegetoid_ended1 = False
vegetoid_ended2 = False
lunch_vegetoid = False
eat_vegetoid = False
talk_vegetoid = False
check_vegetoid = False
vegetoid_end = None
vegetoid_attacking = False
vegetoid_mercy = False
vegetoid_things = False
vegetoid_action_1 = False
vegetoid_action_2 = False
battle_with_vegetoid = False
vegetoid_is_green = False
vegetoid_ate = False
vegetoid_mercy = False
talking_vegetoid = 1
veg_atk_1 = pygame.image.load("images/veg_atk_1.png").convert_alpha()
veg_atk_2 = pygame.image.load("images/veg_atk_2.png").convert_alpha()
veg_atk_3 = pygame.image.load("images/veg_atk_3.png").convert_alpha()
vegetoid_attack = 0
vegetoid_attack_1_timer = 0
vegetoid_attack_1_duration = 0
vegetoid_attack_1_spawn_timer = 0
vegetoid_attack_1_intensity = 0
vegetoid_attack_2_timer = 0
vegetoid_attack_2_duration = 0
vegetoid_attack_2_spawn_timer = 0
vegetoid_attack_2_intensity = 0
vegetoid_green_ate = False
veg_green_atk = pygame.image.load("images/veg_green_atk.png").convert_alpha()
vegetoid_green_spawned = False
is_first_vegetoid = False
is_second_vegetoid = False

# Migosp
migosp_atk_1 = pygame.image.load("images/migosp_atk_1.png").convert_alpha()
migosp_atk_2 = pygame.image.load("images/migosp_atk_2.png").convert_alpha()
dancing_migosp_1 = pygame.image.load("images/dancing_migosp_1.png").convert_alpha()
dancing_migosp_2 = pygame.image.load("images/dancing_migosp_2.png").convert_alpha()
is_migosp = False
talking_migosp = 1
talk_migosp = False
check_migosp = False
migosp_action = False
check_battle = False
battle_choosen = 1
migosp_def = 5
migosp_hp = 40
max_migosp_hp = 40
battle_with_migosp = False
migosp_attack = 0
migosp_attack_active = False
migosp_attack_timer = 0
migosp_attack_duration = 10000
migosp_attack_spawn_timer = 0
migosp_attack_intensity = 50
migosp_barriers = []
migosp_current_sprite_index = 0
migosp_sprite_timer = 0
migosp_block_up = False
migosp_block_down = False
migosp_block_left = False
migosp_block_right = False

# Ruins 19-23
column_up = pygame.image.load("images/column_up.png").convert_alpha()
column_down = pygame.image.load("images/column_down.png").convert_alpha()
opened_spike_19_23 = pygame.image.load("images/opened_spike_19_23.png").convert_alpha()

# The tree
tree_msg = [
    "* Всякий раз, когда это старое древо\n  растит листья, они опадают."
]

# Toriel House
home_msg_1 = [
    "* Острые концы инструментов\n  былизатуплены в целях безопасности."
]
home_msg_2 = [
    "* Книга по истории.\n* Одна из случайных страниц...",
    "* Оказывшись в ловушке барьера\n  и испугавшись дальнейших\n  нападений людей, мы отступили.",
    "* Далеко, далеко вглубь земли\n  мы шли, пока не достигли\n  конца пещеры.",
    "* Это место стало нашим новым\n  домом, и мы назвали его...",
    "* \"ДОМ\".",
    "* Наш король велик, но\n  придумывать названия у\n  него получается так себе."
]
home_msg_3 = [
    "* Огонь совсем не горяч...\n* Он просто теплый. Вы даже\n  можете засунуть в него руки."
]
home_msg_4 = [
    "* (По размеру как раз для Ториэль.)"
]
home_msg_5 = [
    "* В раковине застряло\n  немного белого меха."
]
home_msg_6 = [
    "* По каким-то причинам\n  в холодильнике лежит\n  дорогой шоколад."
]
home_msg_7 = [
    "* В буфете стоят формочки\n  для печенья в виде\n  пряничных монстров."
]
home_msg_8 = [
    "* Что за приятный запах...\n* Однако слишком горячо,\n  чтобы есть."
]
home_msg_9 = [
    "* Плита очень чистая.\n* Похоже, Ториэль использует\n  огненную магию вместо нее."
]
home_msg_10 = [
    "* Вы уже видели такие цветы\n  раньше, но не знаете,\n  как они называются."
]
home_msg_11 = [
    "* Взгляните на эти классные\n  игрушки!\n* Они совсем вам неинтересны."
]
home_msg_12 = [
    "* (Пустая фоторамка.)\n* (Она вся в пыли...)"
]
home_msg_13 = [
    "* (Сундук с детской обувью\n  разных размеров.)"
]
home_msg_14 = [
    "* Это дневник Ториэль.\n* Прочесть обведенный отрывок?"
]
home_msg_15 = [
    "* Ах, кактус.\n* Настоящий цундере\n  среди растений."
]
home_msg_16 = [
    "* Просто обычное старое ведро...\n\n  с улитками."
]
home_msg_17 = [
    "* Энциклопедия о подземных\n  растениях. Вы открыли\n  по середине.",
    "* \"Рогоз\" - Группа цветущих,\n  болотных растений с коричневым\n  вытянутым початком.",
    "* Более известный под\n  именем \"камыш\"."
]
read = False
read_toriel_book = 1
read_book = False
home_msg_18 = [
    "* Вы заглядываете внутрь...\n* Возмутительно!",
    "* Это ящик с носками Ториэль."
]
home_msg_19 = [
    "* (Определенно крупнее, чем\n  двуспальная кровать.)"
]
home_msg_20 = [
    "* Внутри ящика находятся\n  семена цветков и несколько\n  сломанных мелков."
]
home_msg_21 = [
    "* \"Комната на ремонте\"."
]
home_msg_22 = [
    "* Это ты!"
]
home_msg_23 = [
    "* О!\n* Это же \"камыш\"."
]
home_msg_24 = [
    "* Эти книги потрепанные...\n* Должно быть, их читали много раз."
]
home_msg_25 = [
    "* Внутри лежит старый\n  календарь начала 201Х."
]

# Toriel
toriel_path = [
    {"x": 3070, "y": -620, "wait": True, "tp": False, "dialog": True, "mes": "toriel_mes_2"},  # Стартовая позиция
    {"x": 3070, "y": -1160, "wait": False, "tp": True, "dialog": False, "mes": ""},
    {"x": 3070, "y": -2000, "wait": True, "tp": False, "dialog": False, "mes": ""},  # Точка перед сохранением
    {"x": 3070, "y": -2300, "wait": False, "tp": False, "dialog": False, "mes": ""},
    {"x": 3380, "y": -2630, "wait": False, "tp": False, "dialog": False, "mes": ""},
    {"x": 3290, "y": -2750, "wait": True, "tp": False, "dialog": False, "mes": ""},  # Точка ожидания руины 1
    {"x": 3070, "y": -2750, "wait": False, "tp": False, "dialog": False, "mes": ""},
    {"x": 3070, "y": -2880, "wait": False, "tp": True, "dialog": False, "mes": ""},
    {"x": 3050, "y": -3770, "wait": True, "tp": False, "dialog": True, "mes": "toriel_mes_3"},  # Перед плитами в руинах 2
    {"x": 3300, "y": -3770, "wait": False, "tp": False, "dialog": False, "mes": ""},
    {"x": 3300, "y": -3920, "wait": False, "tp": False, "dialog": False, "mes": ""},
    {"x": 3170, "y": -3920, "wait": False, "tp": False, "dialog": False, "mes": ""},
    {"x": 3170, "y": -4000, "wait": False, "tp": False, "dialog": False, "mes": ""},
    {"x": 3220, "y": -4000, "wait": False, "tp": False, "dialog": False, "mes": ""},
    {"x": 3000, "y": -4000, "wait": False, "tp": False, "dialog": False, "mes": ""},
    {"x": 3000, "y": -3850, "wait": False, "tp": False, "dialog": False, "mes": ""},
    {"x": 3000, "y": -3850, "wait": False, "tp": True, "dialog": False, "mes": ""},
    {"x": 3000, "y": -3850, "wait": True, "tp": False, "dialog": True, "mes": "toriel_mes_4"},  # После прохождения плит
    {"x": 3000, "y": -4020, "wait": False, "tp": True, "dialog": False, "mes": ""},
    {"x": 3120, "y": -4950, "wait": True, "tp": False, "dialog": True, "mes": "toriel_mes_5"},  # Ruins 3
    {"x": 4800, "y": -4950, "wait": False, "tp": False, "dialog": False, "mes": ""},
    {"x": 4800, "y": -4950, "wait": False, "tp": True, "dialog": False, "mes": ""},
    {"x": 4800, "y": -4949, "wait": True, "tp": False, "dialog": True, "mes": "toriel_mes_6"},  # After tumblers
    {"x": 4950, "y": -4949, "wait": False, "tp": True, "dialog": False, "mes": ""},
    {"x": 6000, "y": -5000, "wait": True, "tp": False, "dialog": True, "mes": "toriel_mes_7"},  # Dummy room
    {"x": 6255, "y": -5200, "wait": False, "tp": False, "dialog": False, "mes": ""},
    {"x": 6255, "y": -5200, "wait": False, "tp": True, "dialog": False, "mes": ""},  # 27
    {"x": 6255, "y": -5200, "wait": True, "tp": False, "dialog": True, "mes": "toriel_mes_8"},  # Говорить с манекеном
    {"x": 6255, "y": -5200, "wait": True, "tp": False, "dialog": True, "mes": "toriel_mes_9"},  # Убить манекена
    {"x": 6255, "y": -5300, "wait": False, "tp": True, "dialog": False, "mes": ""},
    {"x": 6355, "y": -6400, "wait": True, "tp": False, "dialog": True, "mes": "toriel_mes_10"},  # Ruins 5
    {"x": 7400, "y": -6400, "wait": False, "tp": False, "dialog": False, "mes": ""},
    {"x": 7400, "y": -6300, "wait": False, "tp": False, "dialog": False, "mes": ""},
    {"x": 8100, "y": -6300, "wait": False, "tp": False, "dialog": False, "mes": ""},
    {"x": 8100, "y": -6350, "wait": False, "tp": False, "dialog": False, "mes": ""},
    {"x": 8400, "y": -6350, "wait": True, "tp": False, "dialog": False, "mes": ""},
    {"x": 8400, "y": -6350, "wait": True, "tp": False, "dialog": True, "mes": "toriel_mes_11"},
    {"x": 8600, "y": -6350, "wait": False, "tp": False, "dialog": False, "mes": ""},  # начало сцены с рукой
    {"x": 8800, "y": -6350, "wait": False, "tp": False, "dialog": False, "mes": ""},
    {"x": 8800, "y": -6490, "wait": False, "tp": False, "dialog": False, "mes": ""},
    {"x": 9000, "y": -6490, "wait": False, "tp": False, "dialog": False, "mes": ""},
    {"x": 9000, "y": -6350, "wait": False, "tp": False, "dialog": False, "mes": ""},
    {"x": 9335, "y": -6350, "wait": False, "tp": False, "dialog": False, "mes": ""},
    {"x": 9335, "y": -6490, "wait": False, "tp": False, "dialog": False, "mes": ""},
    {"x": 9550, "y": -6490, "wait": False, "tp": False, "dialog": False, "mes": ""},  # конец сцены с рукой
    {"x": 9650, "y": -6490, "wait": True, "tp": False, "dialog": False, "mes": ""},
    {"x": 9650, "y": -6490, "wait": True, "tp": False, "dialog": True, "mes": "toriel_mes_12"},
    {"x": 9750, "y": -6490, "wait": False, "tp": True, "dialog": False, "mes": ""},
    {"x": 11000, "y": -6430, "wait": True, "tp": False, "dialog": True, "mes": "toriel_mes_13"},
    {"x": 18500, "y": -6430, "wait": False, "tp": False, "dialog": False, "mes": ""},
    {"x": 18500, "y": -6555, "wait": True, "tp": False, "dialog": False, "mes": ""},
    {"x": 18500, "y": -6555, "wait": True, "tp": False, "dialog": True, "mes": "toriel_mes_14"},
    {"x": 18650, "y": -6555, "wait": False, "tp": False, "dialog": False, "mes": ""},
    {"x": 18650, "y": -6430, "wait": True, "tp": False, "dialog": False, "mes": ""},
    {"x": 18650, "y": -6430, "wait": True, "tp": False, "dialog": True, "mes": "toriel_mes_15"},  # финальное сообщение
    {"x": 19500, "y": -6430, "wait": False, "tp": True, "dialog": False, "mes": ""},
    {"x": 46250, "y": -8650, "wait": True, "tp": False, "dialog": False, "mes": ""},
    {"x": 46250, "y": -8650, "wait": True, "tp": False, "dialog": False, "mes": ""},
    {"x": 46250, "y": -8650, "wait": True, "tp": False, "dialog": True, "mes": "toriel_mes_23"},
    {"x": 46250, "y": -8650, "wait": False, "tp": False, "dialog": False, "mes": ""},
    {"x": 46450, "y": -8950, "wait": False, "tp": False, "dialog": False, "mes": ""},
    {"x": 46250, "y": -9350, "wait": False, "tp": False, "dialog": False, "mes": ""},
    {"x": 46250, "y": -9650, "wait": True, "tp": True, "dialog": False, "mes": ""},
    {"x": 46220, "y": -11035, "wait": True, "tp": False, "dialog": True, "mes": "toriel_mes_24"},
    {"x": 46650, "y": -11035, "wait": False, "tp": True, "dialog": False, "mes": ""},
    {"x": 47890, "y": -11035, "wait": False, "tp": False, "dialog": False, "mes": ""},
    {"x": 47880, "y": -11035, "wait": True, "tp": False, "dialog": False, "mes": ""},
    {"x": 47880, "y": -11035, "wait": True, "tp": False, "dialog": True, "mes": "toriel_mes_25"},
    {"x": 48250, "y": -11035, "wait": True, "tp": False, "dialog": False, "mes": ""},
    {"x": 48250, "y": -11035, "wait": True, "tp": False, "dialog": False, "mes": ""},
    {"x": 48250, "y": -11035, "wait": True, "tp": False, "dialog": True, "mes": "toriel_mes_26"},
    {"x": 48200, "y": -11035, "wait": True, "tp": False, "dialog": False, "mes": ""},
    {"x": 48200, "y": -11035, "wait": True, "tp": False, "dialog": True, "mes": "toriel_mes_27"},
    {"x": 47780, "y": -11035, "wait": False, "tp": True, "dialog": False, "mes": ""},
    {"x": 49870, "y": -9900, "wait": True, "tp": False, "dialog": True, "mes": "toriel_mes_28"},
    {"x": 50970, "y": -9900, "wait": False, "tp": True, "dialog": False, "mes": ""},
    {"x": 50970, "y": -9900, "wait": True, "tp": False, "dialog": True, "mes": "toriel_mes_29"},
    {"x": 51730, "y": -9900, "wait": False, "tp": True, "dialog": False, "mes": ""},
    {"x": 51730, "y": -9900, "wait": True, "tp": False, "dialog": True, "mes": "toriel_mes_30"}, 
    {"x": 51730, "y": -10750, "wait": False, "tp": True, "dialog": False, "mes": ""},
    {"x": 51730, "y": -10750, "wait": True, "tp": True, "dialog": True, "mes": "toriel_mes_31"},
    {"x": 100000, "y": 100000, "wait": False, "tp": True, "dialog": False, "mes": ""},
    {"x": 100000, "y": 100000, "wait": True, "tp": True, "dialog": False, "mes": ""},
    {"x": 100000, "y": 100000, "wait": True, "tp": False, "dialog": False, "mes": ""},
]

toriel_speed = 5
toriel_animation_timer = 0
toriel_animation_speed = 0.2
toriel_hi_counter = 1
toriel_mama_counter = 1
toriel_flirt_counter = 1
toriel_sprites = {
    "down": [], "left": [], "right": [], "up": []
}
toriel_mes_1 = [
    "Что за ужасное\nсущество мучает\nбедное, невинное\nдитя...",
    "Ох, не нужно\nбояться!",
    "Я ТОРИЭЛЬ,\nхранительница РУИН.",
    "Я прохожу через это\nместо каждый день,\nчтобы проверить, не\nупал ли кто-нибудь.",
    "Ты первый человек,\nпопавший сюда за\nстоль долгое время.",
    "Идём!\nЯ проведу тебя\nчерез катакомбы."
]
toriel_mes_2 = [
    "* Сюда."
]
toriel_mes_3 = [
    "* Добро пожаловать в\n  твой новый дом, дитя.",
    "* Позволь мне\n  обучить тебя тому,\n  как устроены РУИНЫ."
]
toriel_mes_4 = [
    "* РУИНЫ полны\n  головоломок.",
    "* Древних связей\n  ловушек и ключей.",
    "* Их нужно решать,\n  чтобы проходить из\n  одной комнаты в другую.",
    "* Пожалуйста, запомни,\n  как они выглядят."
]
toriel_mes_5 = [
    "* Чтобы пройти дальше,\n  необходимо нажать нес-\n  колько переключателей.",
    "* Не переживай,\n  я подписала те,\n  которые тебе нужны."
]
toriel_mes_6 = [
    "* Великолепно!\n* Я горжусь тобой,\n  дитя.",
    "* Давай пройдем в\n  следующую комнату."
]
toriel_mes_7 = [
    "* Дитя, знай, на человека\n  живущего в ПОДЗЕМЕЛЬЕ,\n  могут нападать монстры.",
    "* И тебе необходимо\n  быть готовым к\n  такой ситуации.",
    "* Однако, волноваться\n  не стоит!\n* Процесс прост.",
    "* Когда ты встретишь\n  монстра - ты вступишь\n  в БИТВУ.",
    "* Пока ты в БИТВЕ,\n  постарайся завязать\n  дружескую беседу",
    "* Тяни время.\n  И я приду, чтобы\n  уладить конфликт.",
    "* Попробуй поговорить\n  с манекеном."
]
toriel_mes_8 = [
    "* Ах, очень хорошо!\n* Ты молодец."
]
toriel_mes_9 = [
    "* Ах, манекены\n  не для сражений!\n* Они для общения!",
    "* Мы же не хотим никого\n  поранить, верно?..\n* Пойдем же."
]
toriel_mes_10 = [
    "* В этой комнате есть ещё\n  одна головоломка...",
    "* Интересно, сможешь ли\n  ты справиться с ней?"
]
toriel_mes_11 = [
    "* Вот и головоломка,\n  но...",
    "* Давай, возьми меня\n  за руку на минутку."
]
toriel_mes_12 = [
    "* Кажется, головоломки\n  ещё слишком опасны\n  для тебя."
]
toriel_mes_13 = [
    "* Пока ты отлично\n  справляешься, дитя моё.",
    "* Однако... У меня есть\n  для тебя серьёзная\n  просьба.",
    "* ...",
    "* Доберись до конца этой\n  комнаты своими силами.",
    "* Прости меня за это."
]
toriel_mes_14 = [
    " ..."
]
toriel_mes_15 = [
    "* Привет, дитя моё.\n* Не волнуйся, я не\n  оставляла тебя.",
    "* Всё это время\n  я всего лишь была\n  за колонной.",
    "* Спасибо, что\n  доверяешь мне.",
    "* Это упражнение\n  было весьма важно.",
    "* ... для проверки твоей\n  самостоятельности.",
    "* Я должна отойти по\n  делам, и тебе придётся\n  немного побыть одному.",
    "* Пожалуйста, постой тут.\n* Бродить в одиночку\n  опасно.",
    "* У меня есть идея.\n* Я дам тебе\n  МОБИЛЬНЫЙ ТЕЛЕФОН.",
    "* Если тебе что-нибудь\n  понадобится - просто\n  позвони.",
    "* Будь умницей,\n  договорились?"
]
toriel_mes_16 = [
    "* Это Ториэль. Ты только\n  хотел поздороваться?.. Ну что же.",
    "* \"Привет!\" Надеюсь, этого хватит.\n  Хи-хи.",
]
toriel_mes_17 = [
    "* Это Ториэль. Ты снова хочешь\n  поздороваться?",
    "* \"Приветствую!\" Этого достаточно?",
]
toriel_mes_18 = [
    "* Это Ториэль. Тебе скучно? Я должна\n  была дать тебе книгу. Мои извинения.",
    "* Почему бы тебе не использовать\n  воображение, чтобы развлечь себя?",
    "* Представь, что ты... Монарх! Держи\n  вон ту кучу листьев в железном кулаке.\n  Ты можешь сделать это для меня?",
]
toriel_mes_19 = [
    "* Это Ториэль. Привет, моё дитя.\n  Извини, мне нечего больше сказать.",
    "* Хотя мне было приятно услышать\n  твой голос, правда.",
]
toriel_mes_20 = [
    "* Это Ториэль. Ах? Ты только что\n  назвал меня... \"Мама\"?",
    "* Что ж...",
    "* Я полагаю...",
    "* Ты станешь счастлив?\n  Назвав меня... \"Мамой?\"",
    "* Ну что ж, тогда зови меня как хочешь!",
]
toriel_mes_21 = [
    "* ... ах??? Ох, хех.. хех... Ха-ха-ха!",
    "* Как очаровательно... Я могла бы\n  потрепать тебя за щёчку!",
    "* Ты точно можешь найти себе кого-то\n  получше старой женщины вроде меня."
]
toriel_mes_22 = [
    "* О боже, ты серьёзно?..",
    "* И это после того, как ты сказал, что\n  хочешь называть меня \"мамой\"...",
    "* Ты...",
    "* ...",
    "* \"интересный\" ребёнок.",
]
toriel_mes_23 = [
    "* Батюшки, это заняло\n  больше времени,\n  чем я думала.",
    "* Что ты здесь делаешь,\n  дитя?\n* Тебя ранили?",
    "* Ну, ну, я подлечу тебя.",
    "* Не стоило оставлять\n  тебя надолго.",
    "* Было безответственно\n  пытаться сделать тебе\n  сюрприз таким образом.",
    "* Э-эм...",
    "* Что же, полагаю, я\n  больше не смогу\n  скрывать это.",
    "* Пойдем, дитя!"
]
toriel_mes_24 = [
    "* Ты чувствуешь этот запах?",
    "* Сюрприз!",
    "* Это ириско-коричный пирог.",
    "* Я подумала, мы можем\n  отпраздновать твое\n  прибытие.",
    "* Хочется, чтобы ты\n  хорошо провел время,\n  находясь здесь.",
    "* Так что, я отложу\n  улиточный пирог\n  до вечера.",
    "* Пойдем, у меня для тебя есть\n  еще один сюрприз."
]
toriel_mes_25 = [
    "* Вот и он!"
]
toriel_mes_26 = [
    "* Твоя собственная\n  комната. Я надеюсь,\n  тебе понравится!"
]
toriel_mes_27 = [
    "* ...",
    "* Что-то подгорает?..\n* М-м, чувствуй себя\n  как дома!"
]
toriel_mes_28 = [
    "* Ты хочешь узнать, как\n  вернуться \"домой\",\n  не так ли?",
    "* Впереди нас находится\n  конец РУИН.",
    "* Единственный проход\n  в остальную часть\n  подземелья.",
    "* Я собираюсь разрушить его.",
    "* Никто не сможет\n  выбраться снова.",
    "* Теперь будь хорошим\n  ребенком и поднимись\n  наверх."
]
toriel_mes_29 = [
    "* Каждый человек, что\n  попадает сюда, встречает\n  одну судьбу.",
    "* Я вижу это снова\n  и снова.",
    "* Они приходят.", 
    "* Они уходят.",
    "* Они умирают.",
    "* Ты наивное дитя...\n* Если ты покинешь РУИНЫ...",
    "* Он...\n* АЗГОР...\n* Убьет тебя.",
    "* Я лишь защищаю тебя,\n  ты это понимаешь?",
    "* ... иди в свою комнату."
]
toriel_mes_30 = [
    "* Не пытайся меня\n  остановить.",
    "* Это последнее\n  предупреждение\n  для тебя."
]
toriel_mes_31 = [
    "* Ты так сильно\n  хочешь уйти?",
    "* Хм.",
    "* Ты такой же, как и\n  остальные.",
    "* Есть только одно\n  решение этой ситуации.",
    "* Докажи...",
    "* Докажи мне, что ты\n  достаточно силен,\n  чтобы выжить."
]

toriel_chair_mes_1 = [
    "* Ну здравствуй, малютка!",
    "* Пиpoг eщe нe oстыл."
]
toriel_chair_mes_2 = [
    "* Сладких снов."
]
toriel_chair_mes_3 = [
    "* Значит, ты предпочтёшь\n  не ложиться и поболтать\n  со мной?",
    "* 3дecь тaк мноrо стapых\n  книг, которыми я хочу\n  поделиться.",
    "* Я хочу показать тeбe\n  моё любимое место\n  для охоты на жуков.",
    "* Также я приготовила\n  программу для твоего\n  образования.",
    "* Это может стать\n  для тебя\n  неожиданностью...",
    "* Но я всегда хотела\n  быть yчителем.",
    "* Bообщe, возможно,\n  это не слишком\n  удивительно.",
    "* И ВСЕ ЖЕ.",
    "*Я paда, что ты\n  живешь здесь.",
    "* Тебе чего-то\n  хотелось?"
]
toriel_chair_mes_3_1 = [
    "* Тебе чего-то хотелось?"
]
toriel_chair_mes_4 = [
    "* Что ж, поговори со мной\n  снова, если тeбe\n  что-нибудь понадобится."
]
toriel_chair_mes_4_1 = [
    "* Что?\n* Теперь... это твой дом.",
    "* Эм... хочешь послушать что я сейчас читаю?"
]
toriel_chair_mes_5 = [
    "* О, здравствуй!",
    "* Teбe хотелось\n  послушать об этой\n  книге, что я читаю?",
    "* Она называется\n \"72 Применения\n  Улиткам\"."
]
toriel_chair_mes_6 = [
    "* Было ли тебе известно,\n  что улитки...",
    "* Имеют язык, похожий\n  на бензопилу, который\n  нaзывaeтся Радулой?"
]
toriel_chair_mes_7 = [
    "* Чтo ж, oбpaтиcь ко мнe,\n  если тебе понадобится\n  что-то ещё."
]
toriel_chair_mes_8 = [
    "* Если тебе что-нибудь\n  понадобится, просто\n  спроси."
]
toriel_chair_mes_9 = [
    "* ...",
    "* Мне нужно кое-что\n  сделать.",
    "* Оставайся здесь."
]

chair_choice_action = 1
first_chair_choice = False
second_chair_choice = False
third_chair_choice = False
fourth_chair_choice = False
fifth_chair_choice = False
first_chair_dialogue = True
second_chair_dialogue = False
third_chair_dialogue = False
fourth_chair_dialogue = False
fifth_chair_dialogue = False
sixth_chair_dialogue = False
seventh_chair_dialogue = False
eighth_chair_dialogue = False
ninth_chair_dialogue = False
tenth_chair_dialogue = False
end_chair_dialogue = False
toriel_end = False
is_pie = True

string = []

# Info Froggit 3 variables
froggit_first = False
froggit_first_choice = False
info_froggit_choice_action = 1
froggit_is_useful = False
froggit_is_dump = False
froggit_second_choice = False
froggit_is_stay = False
froggit_is_left = False
froggit_second = False
froggit_third_choice = False
froggit_is_super = False
froggit_is_back = False
stop_froggit_1 = False
stop_froggit_2 = False

# Swithes ruins 19-23 variables
switch_choice_action = 1
switch_choice = False
switch_state_before = False
switch_state_after = False
opened_spike_19_23 = pygame.image.load("images/opened_spike_19_23.png").convert_alpha()
blue_switch = False
green_switch = False
red_switch = False
switch_state_true = False
is_heap_visible = False
heap_new = pygame.image.load("images/heap_new.png").convert_alpha()

# Ruins 24-25
knife_img = pygame.image.load("images/knife.png").convert_alpha()
knife_taken = False
knife_visible = True
info_froggit_knife = [
    "* Ква, ква.\n* (Только между нами двумя...)",
    "* (Я видел, как ТОРИЭЛЬ вышла\n  отсюда не так давно.)",
    "* (Она несла какие-то продукты.)",
    "* (Я не спросил, для чего они...)",
    "* (Мы все боимся говорить с ней.)\n* Ква."
]

# Ruins 26
tree_img = pygame.image.load("images/tree.png").convert_alpha()

# Fire animation
fire_frames = [
    pygame.image.load('images/fire_1.png').convert_alpha(),
    pygame.image.load('images/fire_2.png').convert_alpha(),
    pygame.image.load('images/fire_3.png').convert_alpha(),
]

fire_animation_data = {
    'timer': 0,
    'speed': 0.18,
    'frame': 0,
}

# Mirror
REFLECT_LINE_Y_WORLD = -11050

MIRROR_X_MIN = 49675
MIRROR_X_MAX = 49895

MIRROR_DIRECTION = {
    'up': 'down',
    'down': 'up',
    'left': 'left',
    'right': 'right',
}

mirror_animation_data = {
    'frame': 0,
    'timer': 0,
    'speed': 0.2,
    'direction': 'down',
    'is_moving': False,
}

# Night
is_night = False

# Blanket
pie_slice = pygame.image.load("images/pie_slice.png").convert_alpha()
blanket = pygame.image.load("images/blanket.png").convert_alpha()
blanket_map_x = 48308
blanket_map_y = -12160

is_sleep = False
is_aweking = False

black_screen = pygame.image.load("locs/black_screen.png").convert_alpha()
alpha_ratio = 0

pie_visible = False
pie_taken = False

# Toriel handholding
handholding_active = False
current_toriel_sprites = toriel_sprites

# Toriel ruffle
ruffle_toriel = False
ruffle_done = False
ruffle_start_time = 0
RUFFLE_DURATION = 5000

# Toriel chair
chair_toriel = pygame.image.load("toriel/chair_toriel.png").convert_alpha()

# Toriel Boss
toriel_boss_hp = 440
max_toriel_boss_hp = 440
toriel_boss_atk_1 = 4
toriel_boss_atk_2 = 3
toriel_boss_def = 0
toriel_boss_ended = False
toriel_boss_choice = False
toriel_boss_choice_action = 1
toriel_boss_attacking = False
battle_with_toriel_boss = False
toriel_boss_action_1 = False
toriel_boss_action_2 = False
toriel_boss_things = False
toriel_boss_mercy = False
toriel_boss_end = None
true_victory_toriel_boss = False
toriel_boss_dead = False
toriel_boss_supported = False
mercy_toriel_boss_action = 1
support_toriel_boss = False
threaten_toriel_boss = False
flirt_toriel_boss = False
check_toriel_boss = False
talking_toriel_boss = 1
toriel_boss_checked = False
toriel_boss_flirted = False
toriel_boss_threaten = False
toriel_boss_attack_counter = 0
toriel_boss_support_counter = 0
toriel_boss_mercy_end = False
toriel_boss_atk_1 = pygame.image.load("images/toriel_atk_1.png").convert_alpha()
toriel_boss_atk_2 = pygame.image.load("images/toriel_atk_2.png").convert_alpha()
dialogue_cloud_toriel = pygame.image.load("images/dialogue_cloud_toriel.png").convert_alpha()
toriel_boss_attack = 0
toriel_boss_attack_1_spawn_timer = 0
toriel_boss_attack_1_timer = 0
toriel_boss_attack_1_duration = 0
toriel_boss_attack_2_spawn_timer = 0
toriel_boss_attack_2_timer = 0
toriel_boss_attack_2_duration = 0
TORIEL_POS = (640, 40)
TB_HAND_DMG = 4
TB_FIRE_DMG = 3
TB_WAVE_DMG = 4
TB_EXP_REWARD = 0
TB_GOLD_REWARD = 0
TB_MERCY_NEEDED = 25 
TB_STOP_ATTACK_AT = 12  
TB_BREAK_ONLY_AT = 11     
TB_FINISH_RATIO = 0.5     
TB_GENOCIDE_VALUE = 22  
TB_SPAWN_LEAD = 130 


def tb_wrap(s, width=24):
    """Перенос строк для облачка с репликой."""
    return "\n".join(textwrap.wrap(s, width)) or s


def tb_wrap_all(lines, width=24):
    return [tb_wrap(s, width) for s in lines]


toriel_boss_mes_before = [
    "Ты хочешь узнать, как вернуться «домой», не так ли?",
    "Впереди нас находится конец РУИН.", "Единственный проход в остальную часть подземелья.",
    "Я собираюсь разрушить его.", "Никто больше не сможет уйти.",
    "Теперь будь хорошим ребёнком и поднимись наверх.",
    "Каждого человека, упавшего сюда, постигает одна участь.",
    "Я наблюдала это раз за разом.", "Они приходят.", "Они уходят.", "Они умирают.",
    "Ты наивное дитя...", "Если ты покинешь РУИНЫ...", "Он... АЗГОР... Убьёт тебя.",
    "Я лишь защищаю тебя, понимаешь?", "...иди в свою комнату.",
    "Не пытайся меня остановить.", "Это твоё последнее предупреждение.",
    "Ты так сильно хочешь уйти?", "Хм.", "Ты такой же, как и остальные.",
    "Есть только одно решение этой ситуации.", "Докажи...",
    "Докажи мне, что ты достаточно силён, чтобы выжить.",
]
toriel_boss_mes_before_fled_return = ["Уже?", "Что заставит тебя усвоить урок?"]
toriel_boss_mes_fled = ["Верно. Поднимись наверх."]                    

TB_MENU_START = "* Ториэль преграждает путь!"
TB_MENU_FLAVOR = ["* Ториэль смотрит сквозь вас.", "* Ториэль готовит магическую атаку.",
                  "* Ториэль делает глубокий вдох.", "* Ториэль действует отстранённо."]
TB_MENU_STOPPED = "* ..."

TB_CHECK_TEXT = "* ТОРИЭЛЬ\n* Знает, что для вас лучше."
TB_TALK_LINES = [
    "* Вы не можете придумать хоть какую-нибудь\n  тему для разговора.",
    "* Вы снова попытались придумать,\n  что бы сказать, но...",
    "* Иронично, но, похоже, разговор не является\n  решением в данной ситуации.",
]
TB_TALK_GENOCIDE = "* Не стоит и говорить с ней."

TB_MERCY_LINES = tb_wrap_all([
    ".....", "..... .....", "..... ..... .....", "?..", "Что ты делаешь?", "Сражайся или беги!",
    "Что ты хочешь этим доказать?", "Сражайся или уходи!", "Прекрати.", "Прекрати на меня так смотреть.",
    "Уйди!", "...", "... ...", "Знаю, ты хочешь домой, но...", "Но, пожалуйста... Иди наверх.",
    "Обещаю, что хорошо позабочусь о тебе здесь.", "Знаю, у нас многого нет, но...",
    "У нас может быть хорошая жизнь здесь.", "Почему ты всё усложняешь?", "Пожалуйста, иди наверх.",
    ".....", "Ха-ха...", "Жалко, не правда ли? Я не могу спасти даже одного ребёнка.", "...",
])
TB_MERCY_END = tb_wrap_all([
    "Нет, я понимаю.", "Ты просто будешь несчастлив, застряв здесь внизу.",
    "РУИНЫ становятся очень малы, как только ты начинаешь осваивать их.",
    "Будет неправильным для тебя расти в месте подобном этому.",
    "Мои ожидания... Моё одиночество... Мои страхи...",
    "Ради тебя, моё дитя... Я отодвину их назад.",
    "Если ты и правда хочешь покинуть РУИНЫ...", "Я не буду тебя останавливать.",
    "Однако, когда ты уйдёшь...", "Пожалуйста, не возвращайся.", "Надеюсь, ты понимаешь.",
    "Прощай, моё дитя.",
])
TB_DEATH_LINES = {
    "kill": tb_wrap_all([
        "Аргх...", "Ты сильнее, чем я думала...", "Послушай меня, малыш...",
        "Если ступишь за порог этой двери,", "Ступай так далеко, как только можешь.",
        "В конце концов, ты найдёшь выход.", "... ....",
        "АЗГОР... Не дай АЗГОРУ забрать твою душу.", "Его план не должен осуществиться.",
        ".......", "Ты ведь будешь умницей?", "Дитя моё."]),
    "betrayal": tb_wrap_all([
        "Ты...", "... когда я была полностью уязвима...",
        "А я ещё беспокоилась, что ты не впишешься там...",
        "Эхе-хе-хе!!! Ты действительно ничем не отличаешься от них!", "Ха... Ха..."]),
    "genocide": tb_wrap_all([
        "Т... Ты... Действительно так сильно меня ненавидишь?",
        "Теперь я вижу, кого защищала, держа тебя здесь.", "Не тебя...", "А их!", "Ха... ха..."]),
}

TB_DECOR_RECTS = [
    (20, 20, 500, 420), (20, 20, 390, 220), (270, 20, 140, 420), (408, 120, 112, 60),
    (408, 120, 112, 30), (408, 120, 57, 320), (408, 238, 57, 202),
    (1020, 20, 500, 420), (1130, 20, 390, 220), (1130, 20, 140, 420), (1020, 120, 112, 60),
    (1020, 120, 112, 30), (1020, 120, 57, 320), (1075, 238, 57, 202),
]
TB_BUTTON_RECTS = [(60, 760, 250, 80), (445, 760, 280, 80), (860, 760, 220, 80), (1220, 760, 280, 80)]
TB_BUTTON_LABELS = [("БИТВА", 130), ("ДЕЙСТВ", 515), ("ВЕЩИ", 930), ("ПОЩАДА", 1290)]
TB_BUTTON_HEART_X = [83, 468, 883, 1243]

TB_ACT_ITEMS = [("* Оценить", 160, 475, 100, 490), ("* Говорить", 690, 475, 630, 490)]
TB_ACT_KINDS = {1: "check", 2: "talk"}


def draw_battle_buttons(selected=0):
    for i, (rect, (label, tx)) in enumerate(zip(TB_BUTTON_RECTS, TB_BUTTON_LABELS), start=1):
        color = YELLOW if i == selected else ORANGE
        pygame.draw.rect(screen, color, rect, 6)
        draw_text(label, 56, color, tx, 768)
    if selected:
        screen.blit(heart_image, (TB_BUTTON_HEART_X[selected - 1], 786))


def tb_center_heart(box):
    hw, hh = heart_image.get_size()
    heart_pos[0] = box.centerx - hw // 2
    heart_pos[1] = box.centery - hh // 2


def tb_clamp(v, lo, hi):
    return max(lo, min(hi, v))


class TBFire:
    def __init__(self, x, y, vx=0.0, vy=0.0, dmg=TB_WAVE_DMG, kind="fall"):
        self.x, self.y, self.vx, self.vy = x, y, vx, vy
        self.dmg = dmg
        self.kind = kind      
        self.stopped = False
        self.deflected = False
        self.wait = None          

    def rect(self):
        w, h = toriel_boss_atk_2.get_size()
        return pygame.Rect(int(self.x - w * 0.3), int(self.y - h * 0.3), int(w * 0.6), int(h * 0.6))

    def draw(self, surf):
        surf.blit(toriel_boss_atk_2, toriel_boss_atk_2.get_rect(center=(int(self.x), int(self.y))))


class TBAttack:
    duration = 8.0

    def __init__(self, box):
        self.box = box
        self.t = 0.0
        self.fires = []
        self.finished = False

    def update(self, dt, heart_rect):
        raise NotImplementedError

    def draw(self, surf):
        for f in self.fires:
            f.draw(surf)

    def damage_at(self, heart_rect):
        dmg = 0
        for f in self.fires:
            if self.box.collidepoint(f.x, f.y) and f.rect().colliderect(heart_rect):
                dmg = max(dmg, f.dmg)
        return dmg

    def bounce(self, f, pad=12, loss=0.9):
        b = self.box
        if f.x < b.left + pad:
            f.x, f.vx = b.left + pad, abs(f.vx) * loss
        elif f.x > b.right - pad:
            f.x, f.vx = b.right - pad, -abs(f.vx) * loss
        if f.y < b.top + pad:
            f.y, f.vy = b.top + pad, abs(f.vy) * loss
        elif f.y > b.bottom - pad:
            f.y, f.vy = b.bottom - pad, -abs(f.vy) * loss


class TBHands(TBAttack):
    SWEEP_TIME = 2.4
    TRAIL_STEP = 0.30   
    ARC_DEPTH = 0.22 
    EDGE_MARGIN = 26
    LAUNCH_SPEED = 400.0
    LAUNCH_STAGGER = 0.05 
    FRICTION = 0.6
    WALL_LOSS = 0.9
    STOP_SPEED = 25.0

    def __init__(self, box):
        super().__init__(box)
        self.hands = [False] + ([True] if random.random() < 0.5 else [])
        self.phase = "sweep"
        self.progress = 0.0
        self.trail_cd = 0.0
        self.img = toriel_boss_atk_1
        self.img_flipped = pygame.transform.rotate(toriel_boss_atk_1, 180)

    def hand_pos(self, p, mirrored):
        b, m = self.box, self.EDGE_MARGIN
        k = math.sin(math.pi * p)
        depth = b.height * self.ARC_DEPTH
        if not mirrored:
            return b.left + m + (b.width - 2 * m) * p, b.top + m + depth * k
        return b.right - m - (b.width - 2 * m) * p, b.bottom - m - depth * k

    def hand_rects(self):
        out = []
        for mirrored in self.hands:
            x, y = self.hand_pos(self.progress, mirrored)
            img = self.img_flipped if mirrored else self.img
            out.append((img, img.get_rect(center=(int(x), int(y)))))
        return out

    def update(self, dt, heart_rect):
        self.t += dt
        if self.phase == "sweep":
            self.progress = min(self.t / self.SWEEP_TIME, 1.0)
            self.trail_cd -= dt
            if self.trail_cd <= 0:
                self.trail_cd = self.TRAIL_STEP
                for mirrored in self.hands:
                    x, y = self.hand_pos(self.progress, mirrored)
                    self.fires.append(TBFire(x, y, dmg=TB_FIRE_DMG, kind="stuck"))
            if self.progress >= 1.0:
                self.phase = "bounce"
                for i, f in enumerate(self.fires):
                    f.wait = i * self.LAUNCH_STAGGER
        else:
            moving = False
            damp = self.FRICTION ** dt
            for f in self.fires:
                if f.wait is not None: 
                    f.wait -= dt
                    if f.wait <= 0:
                        ang = math.atan2(heart_rect.centery - f.y, heart_rect.centerx - f.x)
                        f.vx = math.cos(ang) * self.LAUNCH_SPEED
                        f.vy = math.sin(ang) * self.LAUNCH_SPEED
                        f.wait = None
                    moving = True
                    continue
                if f.stopped:
                    continue
                f.x += f.vx * dt
                f.y += f.vy * dt
                self.bounce(f, loss=self.WALL_LOSS)
                f.vx *= damp
                f.vy *= damp
                if math.hypot(f.vx, f.vy) < self.STOP_SPEED:
                    f.vx = f.vy = 0.0
                    f.stopped = True
                else:
                    moving = True
            if not moving:
                self.finished = True

    def draw(self, surf):
        super().draw(surf)
        if self.phase == "sweep":
            for img, r in self.hand_rects():
                surf.blit(img, r)

    def damage_at(self, heart_rect):
        if self.phase == "sweep":
            for _, r in self.hand_rects():
                if r.inflate(-14, -14).colliderect(heart_rect):
                    self.finished = True
                    return TB_HAND_DMG
        return super().damage_at(heart_rect)


class TBWaves(TBAttack):
    duration = 9.0
    FALL_SPEED = 240.0
    SPAWN_STEP = 0.11
    CYCLE = 2.4
    BURST = 1.3
    PHASE_SPEED = 4.0
    MIN_HALF = 60 
    HALF_VAR = 40
    LOW_TOP = 540
    RISE_SPEED = 170.0
    RISE_STEP = 0.5

    def __init__(self, box, low=False):
        super().__init__(box)
        self.low = low
        self.top0 = box.top
        self.floor = box.bottom - 22
        self.cx = box.centerx
        self.burst_idx = -1
        self.spawn_cd = 0.0
        self.side_cd = 0.0

    def update(self, dt, heart_rect):
        self.t += dt
        b = self.box
        if self.low:
            k = min(1.0, self.t / 0.5)
            bottom = b.bottom
            b.top = int(self.top0 + (self.LOW_TOP - self.top0) * k)
            b.height = bottom - b.top

        idx = int(self.t // self.CYCLE)
        if idx != self.burst_idx:
            self.burst_idx = idx
            m = self.MIN_HALF + self.HALF_VAR
            self.cx = tb_clamp(heart_rect.centerx, b.left + 15 + m, b.right - 15 - m)

        if self.t < self.duration - 2.5:
            if (self.t % self.CYCLE) < self.BURST:
                self.spawn_cd -= dt
                if self.spawn_cd <= 0:
                    self.spawn_cd = self.SPAWN_STEP
                    half = self.MIN_HALF + self.HALF_VAR * (0.5 + 0.5 * math.sin(self.t * self.PHASE_SPEED))
                    for sign in (-1, 1):
                        self.fires.append(TBFire(self.cx + sign * half, b.top - TB_SPAWN_LEAD,
                                                 0, self.FALL_SPEED))
            if self.low:
                self.side_cd -= dt
                if self.side_cd <= 0:
                    self.side_cd = self.RISE_STEP
                    if random.random() < 0.5:
                        x = b.left + 18 + random.uniform(0, 35)
                    else:
                        x = b.right - 18 - random.uniform(0, 35)
                    self.fires.append(TBFire(x, self.floor, 0, -self.RISE_SPEED, kind="rise"))

        for f in self.fires[:]:
            if f.kind == "fall":
                f.y += f.vy * dt
                if f.y >= self.floor:
                    f.y, f.vy, f.kind = self.floor, 0.0, "stuck"
            elif f.kind == "rise":
                f.y += f.vy * dt
                if f.y < b.top - 20:
                    self.fires.remove(f)

        if self.t >= self.duration:
            self.finished = True


class TBSpiral(TBAttack):
    duration = 9.0
    FALL_SPEED = 170.0
    WAVE_STEP = 1.4
    SPACING = 26
    WAVE_AMP = 20

    def __init__(self, box):
        super().__init__(box)
        self.wave_cd = 0.0
        self.phase = 0.0

    def update(self, dt, heart_rect):
        self.t += dt
        b = self.box
        self.wave_cd -= dt
        if self.t < self.duration - 3.0 and self.wave_cd <= 0:
            self.wave_cd = self.WAVE_STEP
            self.phase += 0.9
            n = int((b.width - 24) / self.SPACING)
            for i in range(n + 1):
                x = b.left + 12 + i * (b.width - 24) / n
                y = b.top - TB_SPAWN_LEAD + self.WAVE_AMP * math.sin(i * 0.55 + self.phase)
                self.fires.append(TBFire(x, y, 0, self.FALL_SPEED))
        for f in self.fires[:]:
            f.y += f.vy * dt
            if f.y > b.bottom + 25:
                self.fires.remove(f)
        if self.t >= self.duration and not self.fires:
            self.finished = True


class TBBreak(TBAttack):
    duration = 7.0
    REPEL_RADIUS = 55.0     
    REPEL_SPEED = 120.0   
    GRAVITY = 220.0          

    def __init__(self, box):
        super().__init__(box)
        self.spawn_cd = 0.0

    def update(self, dt, heart_rect):
        self.t += dt
        b = self.box
        if self.t < self.duration - 1.5:
            self.spawn_cd -= dt
            if self.spawn_cd <= 0:
                self.spawn_cd = 0.16
                self.fires.append(TBFire(random.uniform(b.left + 15, b.right - 15), b.top - TB_SPAWN_LEAD,
                                         0, random.uniform(170, 230), dmg=0))
        hx, hy = heart_rect.center
        for f in self.fires[:]:
            if not f.deflected:
                dx, dy = f.x - hx, f.y - hy
                dist = math.hypot(dx, dy)
                if dist < self.REPEL_RADIUS:
                    if dist < 1:
                        dx, dy, dist = 1.0, -1.0, 1.414
                    f.vx = dx / dist * self.REPEL_SPEED
                    f.vy = dy / dist * self.REPEL_SPEED
                    f.deflected = True
            else:
                f.vy += self.GRAVITY * dt
            f.x += f.vx * dt
            f.y += f.vy * dt
            if (f.y > b.bottom + 30 or f.y < b.top - TB_SPAWN_LEAD - 60
                    or f.x < b.left - 40 or f.x > b.right + 40):
                self.fires.remove(f)
        if self.t >= self.duration:
            self.finished = True

    def damage_at(self, heart_rect):
        return 0


def tb_make_attack(kind, box):
    return {
        "hands": lambda: TBHands(box),
        "waves1": lambda: TBWaves(box, False),
        "waves2": lambda: TBWaves(box, True),
        "spiral": lambda: TBSpiral(box),
        "break": lambda: TBBreak(box),
    }[kind]()


class TorielBattle:
    BOX = pygame.Rect(580, 460, 380, 250)

    def __init__(self):
        self.reset()

    def reset(self):
        self.state = "menu"
        self.prev_state = None
        self.action = 1
        self.act_idx = 1
        self.act_kind = None
        self.item_idx = 0
        self.item = None
        self.mercy_sel = 0
        self.mercy_count = 0
        self.talk_count = 0
        self.attack = None
        self.last_kind = None
        self.attack_counter = 0
        self.box = self.BOX.copy()
        self.invuln = 0.0
        self.cloud = None
        self.dmg = 0
        self.death_route = "kill"
        self.menu_text = TB_MENU_START

    def pick_attack_kind(self, hp):
        if hp <= 2 or self.mercy_count >= TB_BREAK_ONLY_AT:
            return "break"
        if self.attack_counter == 0:
            return "hands"
        pool = [k for k in ("hands", "waves1", "waves2", "spiral") if k != self.last_kind]
        return random.choice(pool)

    def begin_enemy_turn(self, cloud=None):
        self.state = "intro"
        self.cloud = cloud
        self.box = self.BOX.copy()
        tb_center_heart(self.box)

    def start_attack(self, hp):
        if self.mercy_count >= TB_STOP_ATTACK_AT:   
            self.end_attack(count=False)
            return
        self.last_kind = self.pick_attack_kind(hp)
        self.attack = tb_make_attack(self.last_kind, self.box)
        self.invuln = 0.0
        self.state = "attack"

    def end_attack(self, count=True):
        self.attack = None
        if count:
            self.attack_counter += 1
        self.box = self.BOX.copy()
        self.state = "menu"
        self.action = 1
        self.act_idx = 1
        self.menu_text = TB_MENU_STOPPED if self.mercy_count >= TB_STOP_ATTACK_AT else random.choice(TB_MENU_FLAVOR)

    def spare_attempt(self):
        """Попытка пощады (кнопка Пощадить ИЛИ промах по шкале атаки)."""
        self.mercy_count += 1
        if self.mercy_count >= TB_MERCY_NEEDED:
            self.state = "mercy_done"
        else:
            self.begin_enemy_turn([TB_MERCY_LINES[self.mercy_count - 1]])


tb = TorielBattle()

# End Flowey
end_flowey_mes_with_exp = [
    "* Умно.\n  Ооооооочень умно.",
    "* Думаешь, ты\n  самый умный, да?",
    "* В этом мире\n  убей или будешь убит.",
    "* Так значит, ты\n  смог играть по\n  собственным правилам.",
    "* Ты пощадил жизнь\n  одного существа.",
    "* Фроггит, вимсан.\n  вегетоид, лукс.\n  мигосп, молдсмол.",
    "* Подумай об этих именах.",
    "* Как думаешь,\n  у кого-то из этих\n  монстров есть семьи?",
    "* Как думаешь,\n  у кого-то из них\n  есть друзья?",
    "* Каждый из них мог\n  быть чьей-то Ториэль.",
    "* Чёртов эгоист.",
    "* Кто-то умер\n  из-за тебя.",
]

end_flowey_mes_without_exp = [
    "* Умно.\n  Ооооооочень умно.",
    "* Думаешь, ты\n  самый умный, да?",
    "* В этом мире\n  убей или будешь убит.",
    "* Так значит, ты\n  смог играть по\n  собственным правилам.",
    "* Ты пощадил жизнь\n  одного существа.",
    "* Хи-хи-хи...",
    "* Уверен, ты\n  чувствуешь себя отлично.",
    "* В этот раз ты\n  никого не убил.",
    "* Но как ты поступишь,\n  если встретишь\n  беспощадного убийцу?",
    "* Ты будешь умирать,\n  умирать и умирать.",
    "* Пока не устанешь пытаться.",
    "* Что будешь делать тогда?",
    "* Убьёшь его, разочаровавшись?",
    "* Или сдашься и\n  оставишь этот мир...",
    "* ...и позволишь МНЕ\n  унаследовать силу\n  контролировать всё?",
    "* Я — принц будущего\n  этого мира.",
    "* Не волнуйся, мой\n  юный монарх, я не\n  займусь цареубийством.",
    "* Всё ГОРАЗДО интереснее."
]

end_flowey_genocide_mes = [
    "* Умно.\n  Ооооооочень умно.",
    "* Думаешь, ты\n  самый умный, да?",
    "* В этом мире\n  убей или будешь убит.",
    "* Так значит, ты\n  смог играть по\n  собственным правилам.",
    "* Ты пощадил жизнь\n  одного существа.",
    "* Хи-хи-хи...",
    "* Но не действуй\n  так самоуверенно.",
    "* Я знаю, что ты сделал.",
    "* Ты убил её.",
    "* А затем вернулся,\n  потому что сожалел\n  о содеянном.",
    "* Ха-ха-ха-ха...",
    "* Наивный идиот.",
    "* Думаешь, ты\n  единственный, у кого\n  есть такая сила?",
    "* Сила, способная\n  изменять мир...",
    "* Чисто из-за\n  твоей решимости.",
    "* Возможность\n  играть в Бога!",
    "* Возможность \"СОХРАНЯТЬСЯ\".",
    "* Я думал, что только\n  я владею этой силой. Но...",
    "* Я больше не могу\n  СОХРАНЯТЬСЯ.",
    "* Видимо, ТВОЁ\n  желание этого мира\n  больше, чем МОЁ.",
    "* Ну-ну.",
    "* Наслаждайся этой\n  силой, пока можешь.",
    "* Я буду наблюдать."
]

flowey_end_end = False
end_flowey_laugh = False
flowey_end_names = ["flowey_laugh_end_1", "flowey_laugh_end_2", "flowey_laugh_end_3"]
start_laugh = None
idx = 0
last_switch = None

# Final
end_time = None
screen_undertale = pygame.image.load("locs/screen_undertale.png").convert_alpha()
screen_by_maxsolotlik = pygame.image.load("locs/screen_by_maxsolotlik.png").convert_alpha()

# Main Menu
main_menu_img = pygame.image.load("locs/main_menu.png").convert_alpha()
main_menu_toriel = pygame.image.load("locs/main_menu_toriel.png").convert_alpha()
main_menu_napstablook = pygame.image.load("locs/main_menu_napstablook.png").convert_alpha()
main_menu_action = 1

# Screen update
clock = pygame.time.Clock()

# Dictionary for cashing loaded maps
loaded_maps = {}

# Dictionary for cashing loaded enemies
loaded_enemies = {}

# Loading maps function
def load_map(map_name):
    if map_name in loaded_maps:
        return loaded_maps[map_name]
    else:
        image = pygame.image.load(maps[map_name]).convert_alpha()
        loaded_maps[map_name] = image
        return image


# Loading enemies function
def load_enemies(enemy_name):
    if enemy_name in loaded_enemies:
        return loaded_enemies[enemy_name]
    else:
        image = pygame.image.load(enemies[enemy_name]).convert_alpha()
        loaded_enemies[enemy_name] = image
        return image


# Draw text function
def draw_text(text, size, color, xx, yy, line_spacing=None):
    font = pygame.font.Font('font/font.ttf', size)

    if '\n' not in text:
        surface = font.render(text, True, color)
        screen.blit(surface, (xx, yy))
        return

    if line_spacing is None:
        line_spacing = size * 1.2

    lines = text.split('\n')
    for n, line in enumerate(lines):
        text_surface = font.render(line, True, color)
        screen.blit(text_surface, (xx, yy + n * line_spacing))


# Check interaction range function
def is_in_interaction_range(player_poss, object_pos, range_):
    return abs(player_poss[0] - object_pos[0]) < range_ and abs(player_poss[1] - object_pos[1]) < range_


# Switch the music function
def play_music(track_name):
    pygame.mixer.music.load(tracks[track_name])
    pygame.mixer.music.set_volume(0.3)
    pygame.mixer.music.play(-1)


# Fade switching behind soundtracks
def fade_to_music(new_track, fade_time):
    global current_track

    if current_track == new_track:
        return

    pygame.mixer.music.fadeout(fade_time)
    play_music(new_track)
    current_track = new_track


# Save the game function
def save_game(player_xx, player_yy, current_score, current_mercy, current_music, current_exp, savee, moneyy, counter,
              candies_take, ruins_genocide_counter, ruins_pacifist_counter, yellow_text, pink_text, current_armor,
              current_weapon, playtime_seconds, filename="save.json"):
    data = {
        "player_x": player_xx,
        "player_y": player_yy,
        "score": current_score,
        "mercy": current_mercy,
        "music": current_music,
        "exp": current_exp,
        "save": savee,
        "money": moneyy,
        "counter": counter,
        "candies": candies_take,
        "ruins_genocide_counter": ruins_genocide_counter,
        "ruins_pacifist_counter": ruins_pacifist_counter,
        "yellow_text": yellow_text,
        "pink_text": pink_text,
        "armor": current_armor,
        "weapon": current_weapon,
        "playtime": playtime_seconds
    }
    with open(filename, "w", encoding='utf-8') as file:
        json.dump(data, file, ensure_ascii=False)


# Load game settings function
def load_game(filename="save.json"):
    try:
        with open(filename, "r", encoding='utf-8') as file:
            data = json.load(file)
        return (
            data["player_x"], 
            data["player_y"], 
            data["score"], 
            data["mercy"], 
            data["music"], 
            data["exp"], 
            data["save"],
            data["money"],
            data["counter"],
            data["candies"],
            data["ruins_genocide_counter"],
            data["ruins_pacifist_counter"],
            data["yellow_text"],
            data["pink_text"],
            data["armor"],
            data["weapon"],
            data.get("playtime", 0)
        )
    except (FileNotFoundError, json.JSONDecodeError):
        return 620, 350, 0, 0, None, 0, "ПУСТО", 0, 0, 0, 0, 0, True, False, 0, 0, 0


# Save Toriel states function
def save_toriel_state():
    data = {
        "current_point": toriel_current_point,
        "state": toriel_state,
        "visible": toriel_visible,
        "direction": toriel_direction,
        "message_index": toriel_message_index,
        "x": toriel_x,
        "y": toriel_y,
        "animation_frame": toriel_animation_frame,
        "toriel_mes_index": toriel_mes_index,
        "current_mes_var": current_mes_var
    }
    with open("toriel.json", "w", encoding='utf-8') as file:
        json.dump(data, file, ensure_ascii=False)


# Load Toriel states function
def load_toriel_state():
    try:
        with open("toriel.json", "r", encoding='utf-8') as file:
            data = json.load(file)
            return (
                data["current_point"],
                data["state"],
                data["visible"],
                data["direction"],
                data["message_index"],
                data["x"],
                data["y"],
                data["animation_frame"],
                data["toriel_mes_index"],
                data["current_mes_var"]
            )
    except (FileNotFoundError, json.JSONDecodeError):
        return 0, "hidden", False, "down", 0, 3070, -620, 0, 0, "toriel_mes_2"


# Draw life bar function
def draw_life_bar(canvas, xx, yy, width, height, life, max_lives):
    red_rect = pygame.Rect(xx, yy, width, height)
    pygame.draw.rect(canvas, RED, red_rect)

    green_width = int(width * life / max_lives)
    green_rect = pygame.Rect(xx, yy, green_width, height)
    pygame.draw.rect(canvas, YELLOW, green_rect)


# Calculate damage function
def calculate_damage(weapon_atk, lvl_atk, monster_def, bb):
    r = (10 + random.random())
    return round((weapon_atk + lvl_atk - monster_def + r) * bb)


def calculate_stats(cur_lvl):
    hp = 16 + (4 * cur_lvl)
    atk = - 2 + (2 * cur_lvl)
    df = math.floor((cur_lvl - 1) / 4)
    return hp, atk, df


def calculate_lvl(ex):
    levels = [
        (99999, 20),
        (50000, 19),
        (33000, 18),
        (25000, 17),
        (17000, 16),
        (10000, 15),
        (5000, 14),
        (3500, 13),
        (2500, 12),
        (1700, 11),
        (1200, 10),
        (800, 9),
        (500, 8),
        (300, 7),
        (200, 6),
        (120, 5),
        (70, 4),
        (30, 3),
        (10, 2),
        (0, 1)
    ]

    for threshold, level in levels:
        if ex >= threshold:
            return level
    return 1


def get_weapon_name(weapon):
    weapons = [
        (3, "Игруш. Нож"),
        (0, "Палка")
    ]

    for damage, name in weapons:
        if weapon >= damage:
            return name
    return 0


def get_armor_name(armor):
    armors = [
        (3, "Выцветшая Лента"),
        (0, "Бинт"),
    ]

    for defence, name in armors:
        if armor >= defence:
            return name
    return 0


def exp_to_next_level(current_exp):
    levels = [
        (99999, 20),
        (50000, 19),
        (33000, 18),
        (25000, 17),
        (17000, 16),
        (10000, 15),
        (5000, 14),
        (3500, 13),
        (2500, 12),
        (1700, 11),
        (1200, 10),
        (800, 9),
        (500, 8),
        (300, 7),
        (200, 6),
        (120, 5),
        (70, 4),
        (30, 3),
        (10, 2),
        (0, 1)
    ]

    # Получаем текущий уровень
    current_level = calculate_lvl(current_exp)

    # Если уже максимальный уровень
    if current_level == 20:
        return 0

    # Находим порог для следующего уровня
    next_level_threshold = 0  # Инициализируем переменную
    for threshold, level in levels:
        if level == current_level + 1:
            next_level_threshold = threshold
            break

    # Вычисляем сколько EXP нужно
    exp_needed = next_level_threshold - current_exp
    return max(0, exp_needed)


# Handle events function
def handle_events():
    for events in pygame.event.get():
        if events.type == pygame.QUIT:
            return False
        if events.type == pygame.KEYDOWN:
            if (events.key == pygame.K_RETURN or events.key == pygame.K_z) and active_scale:
                return True
    return None


def update_typing_text_with_delay(delta_wait_time, mes):
    global typing_text, typing_progress, typing_timer
    global current_message_index, message_cooldown, is_waiting
    global talk_start_time

    keysss = pygame.key.get_pressed()
    speed_multiplier = 100 if keysss[pygame.K_v] else 1

    if not is_waiting:
        typing_timer += delta_wait_time * speed_multiplier
        if typing_timer >= typing_speed:
            typing_timer = 0
            if typing_progress < len(mes[current_message_index]):
                if keys[pygame.K_v] and typing_progress > 0:
                    typing_text = mes[current_message_index]
                    typing_progress = len(mes[current_message_index])
                else:
                    typing_sound.play()
                    typing_text += mes[current_message_index][typing_progress]
                    typing_progress += 1
            else:
                is_waiting = True
                message_cooldown = message_display_time

                if current_message_index == len(mes) - 1:
                    talk_start_time = time.time()
    else:
        message_cooldown -= delta_wait_time * (4 if keysss[pygame.K_v] else 1)
        if message_cooldown <= 0:
            if current_message_index < len(mes) - 1:
                current_message_index += 1
                typing_text = ""
                typing_progress = 0
                is_waiting = False
            else:
                if time.time() - talk_start_time >= final_message_delay or keysss[pygame.K_v]:
                    current_message_index = 0
                    typing_text = ""
                    typing_progress = 0
                    is_waiting = False
                    talk_start_time = 0
                    return True
    return False


def update_typing_text_without_delay(delta_wait_time, mes):
    global typing_text, typing_progress, typing_timer
    global current_message_index, message_cooldown, is_waiting
    global talk_start_time

    keysss = pygame.key.get_pressed()
    speed_multiplier = 100 if keysss[pygame.K_v] else 1

    if not is_waiting:
        typing_timer += delta_wait_time * speed_multiplier
        if typing_timer >= typing_speed:
            typing_timer = 0
            if typing_progress < len(mes[current_message_index]):
                if keys[pygame.K_v] and typing_progress > 0:
                    typing_text = mes[current_message_index]
                    typing_progress = len(mes[current_message_index])
                else:
                    typing_sound.play()
                    typing_text += mes[current_message_index][typing_progress]
                    typing_progress += 1
            else:
                is_waiting = True
                message_cooldown = message_display_time

                if current_message_index == len(mes) - 1:
                    talk_start_time = time.time()
    else:
        message_cooldown -= delta_wait_time * (4 if keysss[pygame.K_v] else 1)
        if message_cooldown <= 0:
            if current_message_index < len(mes) - 1:
                current_message_index += 1
                typing_text = ""
                typing_progress = 0
                is_waiting = False
            else:
                current_message_index = 0
                typing_text = ""
                typing_progress = 0
                is_waiting = False
                talk_start_time = 0
                return True
    return False


# Player animations function
def load_optimized_sprites():
    sprites = {}
    for direction in ['up', 'down', 'left', 'right']:
        sprites[direction] = [pygame.image.load(f"player/{direction}_{ii}.png").convert_alpha() for ii in range(1, 5)]
    return sprites


player_animations = load_optimized_sprites()

animation_data = {
    'frame': 0,
    'timer': 0,
    'speed': 0.2,
    'direction': 'down',
    'is_moving': False,
    'last_update': 0
}


# Toriel animation
def load_toriel_sprites():
    for direction in ["down", "left", "right", "up"]:
        toriel_sprites[direction] = [
            pygame.image.load(f"Toriel/toriel_{direction}_{iii}.png").convert_alpha()
            for iii in range(1, 5)
        ]


load_toriel_sprites()


# Handholding animation
def load_toriel_handholding_sprites():
    handholding_sprites = {
        "down": [], "left": [], "right": [], "up": []
    }
    for direction in ["down", "left", "right", "up"]:
        handholding_sprites[direction] = [
            pygame.image.load(f"hand_toriel/hand_{direction}_{iii}.png").convert_alpha()
            for iii in range(1, 5)
        ]
    return handholding_sprites


# Ruffle animation
def load_toriel_ruffle_sprites():
    ruffle_sprites = {
        "down": []
    }
    for direction in ["down"]:
        ruffle_sprites[direction] = [
            pygame.image.load(f"ruffle/ruffle_{iii}.png").convert_alpha()
            for iii in range(1, 5)
        ]
    return ruffle_sprites


toriel_handholding_sprites = load_toriel_handholding_sprites()

toriel_ruffle_sprites = load_toriel_ruffle_sprites()

# Define Toriel direction function
def get_toriel_direction(current_x, current_y, target_x, target_y):
    dx = target_x - current_x
    dy = target_y - current_y

    if abs(dx) > abs(dy):
        if handholding_active and dx < 0:
            return "right"
        return "right" if dx > 0 else "left"
    else:
        return "down" if dy > 0 else "up"


# Start Toriel dialog function
def start_toriel_dialog(mes_var):
    global toriel_state, current_mes_var, toriel_mes_index, typing_text, typing_progress
    toriel_state = "talking"
    current_mes_var = mes_var
    toriel_mes_index = 0
    typing_text = ""
    typing_progress = 0


# Update Toriel dialog function
def update_toriel_dialog(delta_time):
    global toriel_mes_index, typing_text, typing_progress, toriel_state, toriel_current_point, toriel_x, toriel_y, can_move

    pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
    pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
    screen.blit(load_enemies("toriel_talking_box"), (150, 580))

    if toriel_mes_index >= len(globals()[current_mes_var]):
        toriel_state = "waiting"
        return

    dialog_completed = update_typing_text_with_delay(delta_time, [globals()[current_mes_var][toriel_mes_index]])

    if dialog_completed:
        toriel_mes_index += 1
        typing_text = ""
        typing_progress = 0
        if toriel_mes_index >= len(globals()[current_mes_var]):
            toriel_x, toriel_y = target["x"], target["y"]
            toriel_current_point += 1
            toriel_state = "walking"
            can_move = True

    draw_text(typing_text, 50, WHITE, 340, 560)


# Save inventory function
def save_inventory(inventory: List[Dict[str, Any]], filename="inventory.json"):
    data = {
        "inventory": inventory,
        "total_items": len(inventory),
        "total_slots_used": len(inventory)
    }

    with open(filename, "w", encoding='utf-8') as file:
        json.dump(data, file, ensure_ascii=False, indent=2)


def load_inventory(filename="inventory.json") -> List[Dict[str, Any]]:
    try:
        with open(filename, "r", encoding='utf-8') as file:
            data = json.load(file)

        return data.get("inventory", [])

    except (FileNotFoundError, json.JSONDecodeError):
        return []


def create_item(name: str, item_type: str, value: int, quantity: int = 1) -> Dict[str, Any]:
    return {
        "name": name,
        "type": item_type,
        "value": value,
        "quantity": quantity
    }


# Add item to inventory
def add_item_to_inventory(inventory: List[Dict[str, Any]],
                          name: str, item_type: str, value: int,
                          quantity: int = 1) -> bool:
    current_slots = len(inventory)

    if current_slots + quantity > 8:
        return False

    for _ in range(quantity):
        inventory.append(create_item(name, item_type, value))

    return True


# Remove item from inventory
def remove_item_from_inventory(inventory: List[Dict[str, Any]],
                               name: str, quantity: int = 1) -> bool:
    items_to_remove = []
    for i, item in enumerate(inventory):
        if item["name"] == name:
            items_to_remove.append(i)

    if len(items_to_remove) < quantity:
        return False

    for i in range(quantity):
        inventory.pop(items_to_remove[i])

    return True


def draw_inventory_menu(screen, inventory):
    global selected_item_index, item_selected, action_index

    # Отрисовка основного меню
    pygame.draw.rect(screen, BLACK, (100, 100, 320, 300), 0)
    pygame.draw.rect(screen, WHITE, (100, 100, 320, 300), 10)
    pygame.draw.rect(screen, BLACK, (100, 410, 320, 250), 0)
    pygame.draw.rect(screen, WHITE, (100, 410, 320, 250), 10)

    draw_text(f"{name}", 42, WHITE, 140, 130)
    draw_text(f"УР {current_lvl}", 42, WHITE, 140, 190)
    draw_text(f"HP {player_hp}", 42, WHITE, 140, 250)
    draw_text(f"$ {money}", 42, WHITE, 140, 310)
    draw_text("ВЕЩИ", 42, WHITE, 230, 440)
    draw_text("СТАТ", 42, WHITE, 230, 500)
    draw_text("ТЕЛ", 42, WHITE, 230, 560)

    # Отрисовка области инвентаря
    pygame.draw.rect(screen, BLACK, (450, 100, 750, 560), 0)
    pygame.draw.rect(screen, WHITE, (450, 100, 750, 560), 10)

    # Отрисовка действий
    draw_text("ИСП", 42, WHITE, 540, 580)
    draw_text("ИНФО", 42, WHITE, 790, 580)
    draw_text("МУСОР", 42, WHITE, 1050, 580)

    # Отрисовка списка предметов
    for i, item in enumerate(inventory):
        if i < 8:  # Максимум 8 предметов
            y_pos = 140 + i * 60
            draw_text(f"{item['name']}", 42, WHITE, 540, y_pos)

    # Отрисовка сердечка (курсора)
    if not item_selected:
        # Сердечко рядом с выбранным предметом
        if len(inventory) > 0 and selected_item_index < len(inventory):
            screen.blit(heart_image, (485, 148 + selected_item_index * 60))
    else:
        # Сердечко рядом с выбранным действием
        action_x_positions = [525, 780, 1040]
        screen.blit(heart_image, (action_x_positions[action_index] - 40, 588))


def handle_inventory_input(inventory):
    global selected_item_index, item_selected, action_index, things_menu, phone_menu

    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:

            # Не обрабатываем ввод, если показывается диалог
            if show_dialogue:
                continue

            if not item_selected:
                # Навигация по предметам
                if event.key == pygame.K_w and selected_item_index > 0:
                    selected_item_index -= 1
                elif event.key == pygame.K_s and selected_item_index < len(inventory) - 1:
                    selected_item_index += 1
                elif event.key == pygame.K_RETURN and len(inventory) > 0:
                    item_selected = True
                    action_index = 0
                elif event.key == pygame.K_BACKSPACE:
                    things_menu = False
                    phone_menu = True
                    selected_item_index = 0

            else:
                # Навигация по действиям
                if event.key == pygame.K_a and action_index > 0:
                    action_index -= 1
                elif event.key == pygame.K_d and action_index < 2:
                    action_index += 1
                elif event.key == pygame.K_w or event.key == pygame.K_BACKSPACE:
                    item_selected = False
                elif event.key == pygame.K_RETURN:
                    handle_item_action(inventory, selected_item_index, action_index)


def handle_item_action(inventory, item_index, action_index):
    global things_menu, phone_menu, phone, phone_move, current_hp, player_hp, current_armor, current_weapon
    global typing_text, selected_item_index, item_selected
    global show_dialogue

    if item_index >= len(inventory):
        return

    item = inventory[item_index]

    if action_index == 0:  # ИСП (использовать)
        if item["type"] == "food":
            heal_amount = item["value"]
            current_hp = min(current_hp + heal_amount, player_hp)
            remove_item_from_inventory(inventory, item["name"])

            typing_text = f"* Вы использовали {item['name']}.\n* Восстановлено {heal_amount} HP."
            show_dialogue = True
            reset_inventory_dialogue()  # Сбрасываем состояние диалога
            item_selected = False

        elif item["type"] == "weapon":
            typing_text = f"* {item['name']} экипировано.\n* +{item['value']} к урону."
            current_weapon = item["value"]
            show_dialogue = True
            reset_inventory_dialogue()
            item_selected = False

        elif item["type"] == "armor":
            typing_text = f"* {item['name']} экипировано.\n* +{item['value']} к защите."
            current_armor = item["value"]
            show_dialogue = True
            reset_inventory_dialogue()
            item_selected = False

    elif action_index == 1:  # ИНФО (информация)
        if item["type"] == "food":
            typing_text = f"* {item['name']}\n* Восстанавливает {item['value']} HP."
        elif item["type"] == "weapon":
            typing_text = f"* {item['name']}\n* +{item['value']} к урону."
        elif item["type"] == "armor":
            typing_text = f"* {item['name']}\n* +{item['value']} к защите."
        else:
            typing_text = f"* {item['name']}\n* Неизвестный тип предмета."

        show_dialogue = True
        reset_inventory_dialogue()
        item_selected = False

    elif action_index == 2:  # МУСОР (выбросить)
        typing_text = f"* Вы выбросили {item['name']}."
        show_dialogue = True
        reset_inventory_dialogue()
        remove_item_from_inventory(inventory, item["name"])
        item_selected = False
        if selected_item_index >= len(inventory) and len(inventory) > 0:
            selected_item_index = len(inventory) - 1


def reset_inventory_state():
    global selected_item_index, item_selected, action_index
    selected_item_index = 0
    item_selected = False
    action_index = 0


def update_inventory_dialogue(delta_time):
    global inventory_typing_text, inventory_typing_progress, inventory_typing_timer
    global inventory_dialogue_completed, typing_text
    global inventory_is_waiting, inventory_message_cooldown, inventory_talk_start_time

    keys = pygame.key.get_pressed()
    speed_multiplier = 100 if keys[pygame.K_v] else 1

    if not inventory_is_waiting:
        # Фаза печати текста
        inventory_typing_timer += delta_time * speed_multiplier

        if inventory_typing_timer >= INVENTORY_TYPING_SPEED:
            inventory_typing_timer = 0
            if inventory_typing_progress < len(typing_text):
                # Пропускаем печать если нажата V и уже начали печатать
                if keys[pygame.K_v] and inventory_typing_progress > 0:
                    inventory_typing_text = typing_text
                    inventory_typing_progress = len(typing_text)
                else:
                    # Печатаем посимвольно
                    inventory_typing_text += typing_text[inventory_typing_progress]
                    inventory_typing_progress += 1
            else:
                # Текст полностью напечатан, переходим к фазе ожидания
                inventory_is_waiting = True
                inventory_message_cooldown = INVENTORY_MESSAGE_DISPLAY_TIME
                inventory_talk_start_time = time.time()
    else:
        # Фаза ожидания после печати
        inventory_message_cooldown -= delta_time * (4 if keys[pygame.K_v] else 1)

        if inventory_message_cooldown <= 0:
            # Задержка закончилась, диалог завершен
            inventory_is_waiting = False
            inventory_dialogue_completed = True
            return True

    return False


def reset_inventory_dialogue():
    global inventory_typing_text, inventory_typing_progress, inventory_typing_timer
    global inventory_dialogue_completed
    inventory_typing_text = ""
    inventory_typing_progress = 0
    inventory_typing_timer = 0
    inventory_dialogue_completed = False


def check_item_exists(inventory_list, item_name):
    for item in inventory_list:
        if item["name"] == item_name:
            return True
    return False


def update_animation(anim_data, delta_time):
    if anim_data['is_moving']:
        anim_data['timer'] += delta_time
        if anim_data['timer'] >= anim_data['speed']:
            anim_data['timer'] = 0
            anim_data['frame'] = (anim_data['frame'] + 1) % 4
    else:
        anim_data['frame'] = 0


def format_playtime(seconds: int) -> str:
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    return f"{hours}:{minutes:02d}"


def reset_game(filename="save.json"):
    if os.path.exists(filename):
        os.remove(filename)


def reset_inventory(filename="inventory.json"):
    if os.path.exists(filename):
        os.remove(filename)


def reset_toriel(filename="toriel.json"):
    if os.path.exists(filename):
        os.remove(filename)


def apply_progress_flags(player_map_x):
    global tumbler1, tumbler2, stone_map_x, ruins_14_flag
    global stone_14_3_move, stone_map_x_14_1, stone_map_x_14_2, stone_map_x_14_3
    global toriel_calls_counter, napstablook_dead, toriel_call_ruins18
    global napst_ruins18_visible, tumbler_ruins_18
    global blue_switch, red_switch, green_switch

    tumbler1 = False
    tumbler2 = False
    stone_map_x = 25100
    ruins_14_flag = True
    stone_14_3_move = 1
    stone_map_x_14_1 = 31160
    stone_map_x_14_2 = 31095
    stone_map_x_14_3 = 31230
    toriel_calls_counter = 0
    napstablook_dead = False
    toriel_call_ruins18 = False
    napst_ruins18_visible = True
    tumbler_ruins_18 = False
    blue_switch = False
    red_switch = False
    green_switch = False

    if player_map_x >= 5740:
        tumbler1 = True
        tumbler2 = True

    if player_map_x >= 25490:
        stone_map_x = 25292

    if player_map_x >= 31950:
        ruins_14_flag = False
        stone_14_3_move = 7
        stone_map_x_14_1 = 31493
        stone_map_x_14_2 = 31493
        stone_map_x_14_3 = 31493

    if player_map_x >= 27500:
        toriel_calls_counter = 4

    if player_map_x >= 36100:
        napstablook_dead = True

    if player_map_x >= 38550:
        toriel_call_ruins18 = True

    if player_map_x >= 40880:
        napst_ruins18_visible = False
        tumbler_ruins_18 = True

    if player_map_x >= 41700:
        blue_switch = True
        red_switch = True
        green_switch = True


# Loading game settings from the JSON file
session_start = time.time()
(player_map_x, player_map_y, score, mercy, current_track, exp, current_save, money,
    player_counter, candies_taken, ruins_genocide_counter, ruins_pacifist_counter,
    yellow_text, pink_text, current_armor, current_weapon, playtime) = load_game("save.json")
(toriel_current_point, toriel_state, toriel_visible, toriel_direction, toriel_message_index,
    toriel_x, toriel_y, toriel_animation_frame, toriel_mes_index, current_mes_var) = load_toriel_state()
inventory = load_inventory()
previous_save = current_save
apply_progress_flags(player_map_x)
current_lvl = calculate_lvl(exp)
player_hp, player_atk, player_def = calculate_stats(current_lvl)
current_hp = player_hp
start_reset = False

while running:
    current_time = pygame.time.get_ticks()
    delta_time = (current_time - animation_data['last_update']) / 1000.0
    animation_data['last_update'] = current_time

    keys = pygame.key.get_pressed()
    new_map_x, new_map_y = player_map_x, player_map_y
    if keys[pygame.K_ESCAPE]:
        running = False

    # Main Menu
    if main_menu:
        # Быстрая обработка событий
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        if player_map_x >= 35900:
            screen.blit(main_menu_napstablook, (0, 0))
        elif player_map_x >= 2500:
            screen.blit(main_menu_toriel, (0, 0))
        else:
            screen.blit(main_menu_img, (0, 0))

        draw_text(name, 35, WHITE, 510, 260)
        draw_text(f"УР {current_lvl}", 35, WHITE, 730, 260)
        draw_text(format_playtime(playtime), 35, WHITE, 920, 260)
        draw_text(current_save, 35, WHITE, 510, 320)

        if main_menu_action == 1:
            draw_text("Продолжить", 35, YELLOW, 530, 420)
            draw_text("Сброс", 35, WHITE, 900, 420)
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_d:
                        main_menu_action = 2
                    elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                        main_menu = False
                        standard = True
                        if current_track is not None:
                            play_music(current_track)
        if main_menu_action == 2:
            draw_text("Продолжить", 35, WHITE, 530, 420)
            draw_text("Сброс", 35, YELLOW, 900, 420)
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_a:
                        main_menu_action = 1
                    elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                        main_menu_action = 0
                        reset_game()
                        reset_inventory()
                        reset_toriel()

                        (player_map_x, player_map_y, score, mercy, current_track, exp, current_save, money,
                            player_counter, candies_taken, ruins_genocide_counter, ruins_pacifist_counter,
                            yellow_text, pink_text, current_armor, current_weapon, playtime) = load_game()
                        (toriel_current_point, toriel_state, toriel_visible, toriel_direction, toriel_message_index,
                            toriel_x, toriel_y, toriel_animation_frame, toriel_mes_index, current_mes_var) = load_toriel_state()
                        inventory = load_inventory()
                        previous_save = current_save

                        apply_progress_flags(player_map_x)

                        current_lvl = calculate_lvl(exp)
                        player_hp, player_atk, player_def = calculate_stats(current_lvl)
                        current_hp = player_hp
                        session_start = time.time()
                        if current_track is not None:
                            play_music(current_track)
                        start_reset = True
        
        if start_reset:
            if time.time() - session_start >= 0.1:
                main_menu = False
                standard = True
                main_menu_action = 1

    # Standard action
    if standard:
        # Быстрая обработка событий
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        if keys[pygame.K_c] and toriel_current_point >= 55:
            phone_move = False
            phone = True
            can_monster_attack = False

        animation_data['is_moving'] = False
        mirror_animation_data['is_moving'] = False

        if 9 <= toriel_current_point <= 16:
            can_move = False

        if player_map_x > 4790 and not (tumbler1 and tumbler2):
            new_map_x = min(new_map_x, 4790)

        if can_move and save_move and phone_move and not handholding_active and not ruffle_toriel:
            if keys[pygame.K_w]:
                new_map_y -= player_speed
                animation_data.update({'direction': 'up', 'is_moving': True})
                mirror_animation_data.update({'direction': MIRROR_DIRECTION['up'], 'is_moving': True})
            if keys[pygame.K_s]:
                new_map_y += player_speed
                animation_data.update({'direction': 'down', 'is_moving': True})
                mirror_animation_data.update({'direction': MIRROR_DIRECTION['down'], 'is_moving': True})
            if keys[pygame.K_a]:
                new_map_x -= player_speed
                animation_data.update({'direction': 'left', 'is_moving': True})
                mirror_animation_data.update({'direction': MIRROR_DIRECTION['left'], 'is_moving': True})
            if keys[pygame.K_d]:
                new_map_x += player_speed
                animation_data.update({'direction': 'right', 'is_moving': True})
                mirror_animation_data.update({'direction': MIRROR_DIRECTION['right'], 'is_moving': True})

        # Update animation
        update_animation(animation_data, delta_time)
        update_animation(mirror_animation_data, delta_time)

        # Check for forbidden areas
        future_rect = pygame.Rect(new_map_x, new_map_y, player_size[0], player_size[1])
        if not any(zone.colliderect(future_rect) for zone in forbidden_zones):
            player_map_x, player_map_y = new_map_x, new_map_y

        # Check for teleportation areas
        if teleports["flowey"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 3035, -420
        if teleports["ruins"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 3035, -1710
        if teleports["ruins2"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 3035, -3600
        if teleports["ruins3"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 2975, -4720
            door_y = -4125
        if teleports["ruins4"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 5740, -4920
        if teleports["ruins5"].colliderect(future_rect) and (score == 2 or mercy == 1):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 6220, -6140
        if teleports["ruins6"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 10765, -6485
        if teleports["ruins7"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 20000, -6460
        if teleports["toCandies"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 20650, -7370
        if teleports["fromCandies"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 20500, -6595
        if teleports["ruins8"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 22515, -5470
        if teleports["fallsDown"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 22995, -3700
        if teleports["fallsUp1"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 22730, -5535
        if teleports["fallsUp2"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 23260, -5525
        if teleports["ruins10"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 24515, -5475
        if teleports["ruins11"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 27515, -5475
        if teleports["flowers_down1"].colliderect(future_rect) or teleports["flowers_down2"].colliderect(future_rect) or teleports["flowers_down3"].colliderect(future_rect) or teleports["flowers_down4"].colliderect(future_rect) or teleports["flowers_down5"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = player_map_x, player_map_y + 1810
        if teleports["flowers_up"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = player_map_x, player_map_y - 1750
        if teleports["ruins12"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 30510, -5080
            33510 - 5100
        if teleports["ruins14"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 33510, -5100
        if teleports["ruins15"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 35500, -5100
        if teleports["toSpider"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 37515, -5090
        if teleports["fromSpider"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 36460, -5090
        if teleports["ruins16"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 37195, -6075
        if teleports["ruins18_down1"].colliderect(future_rect) or teleports["ruins18_down2"].colliderect(future_rect) or teleports["ruins18_down3"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = player_map_x, player_map_y + 1050
            if teleports["ruins18_down3"].colliderect(future_rect):
                player_tp_x = player_map_x + 40
        if teleports["ruins18_down4"].colliderect(future_rect) or teleports["ruins18_down5"].colliderect(future_rect) or teleports["ruins18_down6"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = player_map_x, player_map_y + 1000
            if teleports["ruins18_down6"].colliderect(future_rect):
                player_tp_x = player_map_x + 40
        if teleports["ruins18_up1"].colliderect(future_rect) or teleports["ruins18_up2"].colliderect(future_rect) or teleports["ruins18_up3"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = player_map_x, player_map_y - 1020
            if teleports["ruins18_up3"].colliderect(future_rect):
                player_tp_x = player_map_x - 100
        if teleports["ruins18_up4"].colliderect(future_rect) or teleports["ruins18_up5"].colliderect(future_rect) or teleports["ruins18_up6"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = player_map_x, player_map_y - 1430
            if teleports["ruins18_up6"].colliderect(future_rect):
                player_tp_x = player_map_x - 100
        if teleports["ruins19"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 41705, -6220
        if teleports["ruins20"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 46830, -5170
        if teleports["ruins21"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 44710, -4530
        if teleports["ruins22"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 43925, -6130
        if teleports["from_central_room"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 42190, -6415
        if teleports["ruins24"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 45635, -6925
        if teleports["to_castle"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 48145, -7920
        if teleports["from_castle"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 48150, -7100
        if teleports["ruins25"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 46220, -8440
        if teleports["ruins26"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 46180, -10850
        if teleports["home12"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 44630, -11020
        if teleports["home21"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 45720, -11020
        if teleports["home23"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 43900, -12100
        if teleports["home32"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 43890, -11480
        if teleports["home14"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 47740, -11010
        if teleports["home41"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 46640, -11000
        if teleports["home45"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 48310, -11900
        if teleports["home54"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 48200, -11120
        if teleports["home46"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 49550, -11880
        if teleports["home64"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 48860, -11130
        if teleports["from_home"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 49260, -10060
        if teleports["ruins27"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 51790, -11600
        if teleports["ruins28"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 51760, -15890
        if teleports["the_end"].colliderect(future_rect):
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 100000, 100000

        # Calculate camera offset
        if handholding_active or ruffle_toriel:
            camera_offset_x = toriel_x - player_x
            camera_offset_y = toriel_y - player_y
        else:
            camera_offset_x = player_map_x - player_x
            camera_offset_y = player_map_y - player_y

        # Positions on the screen
        flowey_screen_x = flowey_pos[0] - camera_offset_x
        flowey_screen_y = flowey_pos[1] - camera_offset_y
        save1_screen_x = save1[0] - camera_offset_x
        save1_screen_y = save1[1] - camera_offset_y
        player_screen_pos = (player_x, player_y)

        # Draw the map
        screen.fill(BLACK)
        screen.blit(load_map("start"), (-camera_offset_x, -camera_offset_y))
        screen.blit(load_map("flowey"), (-camera_offset_x + 2520, -camera_offset_y - 1212))
        screen.blit(load_map("ruins1"), (-camera_offset_x + 2370, -camera_offset_y - 3100))
        screen.blit(load_map("ruins2"), (-camera_offset_x + 2370, -camera_offset_y - 4200))
        screen.blit(load_map("ruins3"), (-camera_offset_x + 2370, -camera_offset_y - 5400))
        screen.blit(load_map("ruins4"), (-camera_offset_x + 5730, -camera_offset_y - 5400))
        screen.blit(load_map("ruins5"), (-camera_offset_x + 5720, -camera_offset_y - 6800))
        screen.blit(load_map("ruins6"), (-camera_offset_x + 10720, -camera_offset_y - 6800))
        screen.blit(load_map("ruins7"), (-camera_offset_x + 20000, -camera_offset_y - 6800))
        screen.blit(load_map("ruins8"), (-camera_offset_x + 20000, -camera_offset_y - 8000))
        screen.blit(load_map("ruins9"), (-camera_offset_x + 22500, -camera_offset_y - 5800))
        screen.blit(load_map("ruins10"), (-camera_offset_x + 22500, -camera_offset_y - 4000))
        screen.blit(load_map("ruins11"), (-camera_offset_x + 24500, -camera_offset_y - 5800))
        screen.blit(load_map("ruins12"), (-camera_offset_x + 27500, -camera_offset_y - 5800))
        screen.blit(load_map("ruins13"), (-camera_offset_x + 27600, -camera_offset_y - 4000))
        screen.blit(load_map("ruins14"), (-camera_offset_x + 30500, -camera_offset_y - 5480))
        screen.blit(load_map("ruins15"), (-camera_offset_x + 33500, -camera_offset_y - 5480))
        screen.blit(load_map("ruins16"), (-camera_offset_x + 35500, -camera_offset_y - 5480))
        screen.blit(load_map("ruins17"), (-camera_offset_x + 37500, -camera_offset_y - 5480))
        screen.blit(load_map("ruins18"), (-camera_offset_x + 36700, -camera_offset_y - 6880))
        screen.blit(load_map("ruins19"), (-camera_offset_x + 41700, -camera_offset_y - 6880))
        screen.blit(load_map("ruins20"), (-camera_offset_x + 46000, -camera_offset_y - 5480))
        screen.blit(load_map("ruins21"), (-camera_offset_x + 43500, -camera_offset_y - 5480))
        screen.blit(load_map("ruins22"), (-camera_offset_x + 43500, -camera_offset_y - 7380))
        screen.blit(load_map("ruins23"), (-camera_offset_x + 45130, -camera_offset_y - 6230))
        screen.blit(load_map("ruins24"), (-camera_offset_x + 45630, -camera_offset_y - 7880))
        screen.blit(load_map("ruins25"), (-camera_offset_x + 47620, -camera_offset_y - 8620))
        screen.blit(load_map("ruins26"), (-camera_offset_x + 45720, -camera_offset_y - 10120))

        screen.blit(load_map("home1"), (-camera_offset_x + 45720, -camera_offset_y - 11500))
        screen.blit(load_map("home2"), (-camera_offset_x + 43720, -camera_offset_y - 11500))
        screen.blit(load_map("home3"), (-camera_offset_x + 43720, -camera_offset_y - 12500))
        screen.blit(load_map("home4"), (-camera_offset_x + 47720, -camera_offset_y - 11500))
        if is_night:
            screen.blit(load_map("home5_night"), (-camera_offset_x + 47720, -camera_offset_y - 12500))
        else:
            screen.blit(load_map("home5"), (-camera_offset_x + 47720, -camera_offset_y - 12500))
        screen.blit(load_map("home6"), (-camera_offset_x + 49220, -camera_offset_y - 12500))
        screen.blit(load_map("ruins27"), (-camera_offset_x + 49220, -camera_offset_y - 11000))
        screen.blit(load_map("ruins28"), (-camera_offset_x + 51650, -camera_offset_y - 15150))
        screen.blit(load_map("flowey_end"), (-camera_offset_x + 51250, -camera_offset_y - 17000))

        if toriel_current_point == 74 and not toriel_end:
            screen.blit(chair_toriel, (44050 - camera_offset_x, -11340 - camera_offset_y))

        if -11260 <= player_map_y <= -11200 and 46320 > player_map_x > 46300 and toriel_current_point <= 74 and not toriel_end:
            player_map_x = 46300

        # Draw ruins5 items
        if 8450 < toriel_x < 8670:
            screen.blit(spike, (8535 - camera_offset_x, -6332 - camera_offset_y))
            screen.blit(spike, (8535 - camera_offset_x, -6265 - camera_offset_y))
        if 8515 < toriel_x < 8735:
            screen.blit(spike, (8602 - camera_offset_x, -6332 - camera_offset_y))
            screen.blit(spike, (8602 - camera_offset_x, -6265 - camera_offset_y))
        if 8580 < toriel_x < 8800:
            screen.blit(spike, (8669 - camera_offset_x, -6332 - camera_offset_y))
            screen.blit(spike, (8669 - camera_offset_x, -6265 - camera_offset_y))

        if 8645 < toriel_x < 8865 and -6350 >= toriel_y > -6370:
            screen.blit(spike, (8736 - camera_offset_x, -6265 - camera_offset_y))
        if 8645 < toriel_x < 8865 and -6350 >= toriel_y > -6430:
            screen.blit(spike, (8736 - camera_offset_x, -6332 - camera_offset_y))
        if 8710 < toriel_x < 8930 and -6350 >= toriel_y > -6370:
            screen.blit(spike, (8804 - camera_offset_x, -6265 - camera_offset_y))
        if 8710 < toriel_x < 8930 and -6350 >= toriel_y > -6430:
            screen.blit(spike, (8804 - camera_offset_x, -6332 - camera_offset_y))

        if 8800 <= toriel_x < 8865 and -6350 > toriel_y >= -6490:
            screen.blit(spike, (8736 - camera_offset_x, -6399 - camera_offset_y))
        if 8800 <= toriel_x < 8865 and -6400 > toriel_y >= -6490:
            screen.blit(spike, (8736 - camera_offset_x, -6466 - camera_offset_y))
        if 8800 <= toriel_x < 8930 and -6350 > toriel_y >= -6490:
            screen.blit(spike, (8804 - camera_offset_x, -6399 - camera_offset_y))
        if 8800 <= toriel_x < 8930 and -6400 > toriel_y >= -6490:
            screen.blit(spike, (8804 - camera_offset_x, -6466 - camera_offset_y))

        if 8800 < toriel_x < 8995:
            screen.blit(spike, (8870 - camera_offset_x, -6399 - camera_offset_y))
            screen.blit(spike, (8870 - camera_offset_x, -6466 - camera_offset_y))

        if 8865 < toriel_x <= 9000 and -6400 > toriel_y >= -6490:
            screen.blit(spike, (8936 - camera_offset_x, -6466 - camera_offset_y))
        if 8865 < toriel_x <= 9000 and -6350 > toriel_y >= -6490:
            screen.blit(spike, (8936 - camera_offset_x, -6399 - camera_offset_y))
        if 8930 < toriel_x <= 9000 and -6400 > toriel_y >= -6490:
            screen.blit(spike, (9005 - camera_offset_x, -6466 - camera_offset_y))
        if 8930 < toriel_x <= 9000 and -6350 > toriel_y >= -6490:
            screen.blit(spike, (9005 - camera_offset_x, -6399 - camera_offset_y))

        if 8930 <= toriel_x < 9065 and -6350 >= toriel_y > -6430:
            screen.blit(spike, (8938 - camera_offset_x, -6332 - camera_offset_y))
        if 8930 <= toriel_x < 9065 and -6350 >= toriel_y > -6370:
            screen.blit(spike, (8938 - camera_offset_x, -6265 - camera_offset_y))
        if 9000 <= toriel_x < 9130 and -6350 >= toriel_y > -6430:
            screen.blit(spike, (9005 - camera_offset_x, -6332 - camera_offset_y))
        if 9000 <= toriel_x < 9130 and -6350 >= toriel_y > -6370:
            screen.blit(spike, (9005 - camera_offset_x, -6265 - camera_offset_y))

        if 9000 < toriel_x < 9195:
            screen.blit(spike, (9072 - camera_offset_x, -6332 - camera_offset_y))
            screen.blit(spike, (9072 - camera_offset_x, -6265 - camera_offset_y))
        if 9065 < toriel_x < 9260:
            screen.blit(spike, (9138 - camera_offset_x, -6332 - camera_offset_y))
            screen.blit(spike, (9138 - camera_offset_x, -6265 - camera_offset_y))
        if 9130 < toriel_x < 9320:
            screen.blit(spike, (9204 - camera_offset_x, -6332 - camera_offset_y))
            screen.blit(spike, (9204 - camera_offset_x, -6265 - camera_offset_y))

        if 9195 < toriel_x < 9385 and -6350 >= toriel_y > -6430:
            screen.blit(spike, (9272 - camera_offset_x, -6332 - camera_offset_y))
        if 9195 < toriel_x < 9385 and -6350 >= toriel_y > -6380:
            screen.blit(spike, (9272 - camera_offset_x, -6265 - camera_offset_y))
        if 9260 < toriel_x < 9450 and -6350 >= toriel_y > -6430:
            screen.blit(spike, (9340 - camera_offset_x, -6332 - camera_offset_y))
        if 9260 < toriel_x < 9450 and -6350 >= toriel_y > -6380:
            screen.blit(spike, (9340 - camera_offset_x, -6265 - camera_offset_y))

        if 9195 < toriel_x < 9385 and -6400 > toriel_y >= -6490:
            screen.blit(spike, (9272 - camera_offset_x, -6466 - camera_offset_y))
        if 9195 < toriel_x < 9385 and -6350 > toriel_y >= -6490:
            screen.blit(spike, (9272 - camera_offset_x, -6399 - camera_offset_y))
        if 9260 < toriel_x < 9450 and -6400 > toriel_y >= -6490:
            screen.blit(spike, (9340 - camera_offset_x, -6466 - camera_offset_y))
        if 9260 < toriel_x < 9450 and -6350 > toriel_y >= -6490:
            screen.blit(spike, (9340 - camera_offset_x, -6399 - camera_offset_y))

        if 9385 < toriel_x < 9550:
            screen.blit(spike, (9406 - camera_offset_x, -6399 - camera_offset_y))
            screen.blit(spike, (9406 - camera_offset_x, -6466 - camera_offset_y))

        # Check for tumblers are turned on
        if tumbler1 and tumbler2:
            screen.blit(spikes, (4855 - camera_offset_x, -4940 - camera_offset_y))

        # Draw plates
        if toriel_x >= 3150 and toriel_y == -3770:
            plate1 = True
        if toriel_x >= 3300 and toriel_y == -3770:
            plate2 = True
        if toriel_x == 3300 and toriel_y >= -3920:
            plate3 = True
        if toriel_x <= 3170 and toriel_y == -3920:
            plate4 = True
        if toriel_x >= 3220 and toriel_y == -4000:
            tumbler_ruins_2 = True
        if is_in_interaction_range((player_map_x, player_map_y), (3210, -3720), 20):
            plate5 = True
        if is_in_interaction_range((player_map_x, player_map_y), (3210, -3850), 20):
            plate6 = True

        if plate1:
            screen.blit(tapped_plate, (3140 - camera_offset_x, -3730 - camera_offset_y))
        if plate2:
            screen.blit(tapped_plate, (3272 - camera_offset_x, -3730 - camera_offset_y))
        if plate3:
            screen.blit(tapped_plate, (3272 - camera_offset_x, -3862 - camera_offset_y))
        if plate4:
            screen.blit(tapped_plate, (3140 - camera_offset_x, -3862 - camera_offset_y))
        if tumbler_ruins_2:
            screen.blit(tumbler_ruins_2_img, (3221 - camera_offset_x, -4025 - camera_offset_y))
        if plate5:
            screen.blit(tapped_plate_by_player, (3207 - camera_offset_x, -3663 - camera_offset_y))
        if plate6:
            screen.blit(tapped_plate_by_player, (3207 - camera_offset_x, -3795 - camera_offset_y))

        screen.blit(door_ruins_2, (door_x - camera_offset_x, door_y - camera_offset_y))
        if plate1 and plate2 and plate3 and plate4 and tumbler_ruins_2 and door_y >= -4350 and player_map_y >= -4500:
            door_y -= 5

        # Draw candies plate
        if candies_taken >= 4:
            screen.blit(crashed_candies, (20605 - camera_offset_x, -7696 - camera_offset_y))

        current_image = player_animations[animation_data['direction']][animation_data['frame']]

        # Check for interaction with candies
        if (is_in_interaction_range((player_map_x, player_map_y), candy_pos, interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and candies_action == 0 and candies_taken < 4):
            take_candies = True
        if (is_in_interaction_range((player_map_x, player_map_y), candy_pos, interaction_range)
                and take_candies):
            save_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, candies_mes_1)

            if dialogue_completed:
                candies = True
                take_candies = False
                candies_action = 1

            draw_text(typing_text, 50, WHITE, 160, 560)

        # Draw flowey
        if score < 1:
            screen.blit(load_enemies("flowey_world"), (flowey_screen_x, flowey_screen_y))

        # Flowey talking
        if player_map_y <= -500 and score < 1:
            can_move = False
            # Music switching
            fade_to_music("flowey", 1000)
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            screen.blit(load_enemies("kind_flowey"), (150, 580))
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, flowey_mes_1)

            if dialogue_completed:
                standard = False
                battle_with_flowey = True

            draw_text(typing_text, 50, WHITE, 340, 560)

        # Toriel
        if score >= 1 and not toriel_visible:
            toriel_visible = True
            toriel_state = "talking"
            toriel_message_index = 0
            typing_text = ""
            typing_progress = 0

        if toriel_visible:
            if (toriel_current_point == 71 and toriel_state != "talking"
                    and not ruffle_toriel and not ruffle_done):
                ruffle_toriel = True
                ruffle_start_time = pygame.time.get_ticks()
                current_toriel_sprites = toriel_ruffle_sprites
                toriel_animation_frame = 0
                toriel_animation_timer = 0
                toriel_state = "ruffling"

            if toriel_current_point == 81:
                standard = False
                tb.reset()
                toriel_boss_hp = max_toriel_boss_hp
                toriel_boss = True

            target = toriel_path[toriel_current_point]
            if toriel_state == "walking":
                toriel_direction = get_toriel_direction(toriel_x, toriel_y, target["x"], target["y"])

            if toriel_state == "walking":
                if toriel_current_point in (48, 49, 50, 51):
                    toriel_speed = 10
                elif toriel_current_point in (73, 74):
                    toriel_speed = 12
                elif toriel_current_point in (75, 76, 77, 78, 79):
                    toriel_speed = 10
                elif toriel_current_point in (80, 81):
                    toriel_speed = 1000
                elif not handholding_active:
                    toriel_speed = 5

                can_move = True
                toriel_direction = get_toriel_direction(toriel_x, toriel_y, target["x"], target["y"])

                # Движение к цели
                dx = target["x"] - toriel_x
                dy = target["y"] - toriel_y
                distance = max(1, math.sqrt(dx * dx + dy * dy))

                # Нормализованное движение
                toriel_x += (dx / distance) * toriel_speed * delta_time * 60
                toriel_y += (dy / distance) * toriel_speed * delta_time * 60

                # Анимация движения
                toriel_animation_timer += delta_time
                if toriel_animation_timer >= toriel_animation_speed:
                    toriel_animation_timer = 0
                    toriel_animation_frame = (toriel_animation_frame + 1) % 4

                # Проверка достижения точки
                if distance < 5:
                    toriel_x, toriel_y = target["x"], target["y"]
                    toriel_current_point += 1

                    if target["wait"] and target["dialog"]:
                        start_toriel_dialog(target["mes"])

                    if target["tp"]:
                        toriel_state = "teleporting"
                    elif target["wait"]:
                        toriel_state = "waiting"
                        toriel_animation_frame = 0

            elif (toriel_state == "waiting" and
                    toriel_path[toriel_current_point]["wait"] and
                    toriel_path[toriel_current_point]["dialog"] and
                    is_in_interaction_range((player_map_x, player_map_y), (toriel_x, toriel_y),
                                            interaction_range + 30)):
                if toriel_current_point == 27 and score == 2:
                    toriel_current_point += 1
                if toriel_current_point == 28 and score == 1:
                    toriel_current_point += 1

                if ((toriel_current_point == 22 and tumbler1 and tumbler2) or (toriel_current_point != 22 and
                                                                               toriel_current_point != 27) or
                        (toriel_current_point == 27 and (score == 2 or mercy == 1))):
                    start_toriel_dialog(toriel_path[toriel_current_point]["mes"])

                can_move = False

            elif toriel_current_point == 56 and player_map_y <= -8400:
                toriel_current_point += 2

            elif toriel_state == "talking":
                update_toriel_dialog(delta_time)

            elif toriel_state == "ruffling":
                can_move = False

                # Анимация поглаживания на месте
                toriel_animation_timer += delta_time
                if toriel_animation_timer >= toriel_animation_speed:
                    toriel_animation_timer = 0
                    frames = current_toriel_sprites[toriel_direction]
                    toriel_animation_frame = (toriel_animation_frame + 1) % len(frames)

                # Через 5 секунд: обычный спрайт и сразу диалог 27
                if pygame.time.get_ticks() - ruffle_start_time >= RUFFLE_DURATION:
                    ruffle_toriel = False
                    ruffle_done = True
                    current_toriel_sprites = toriel_sprites
                    toriel_animation_frame = 0
                    toriel_animation_timer = 0
                    toriel_current_point = 72
                    start_toriel_dialog(toriel_path[72]["mes"])

            elif toriel_state == "teleporting":
                can_move = True
                next_target = toriel_path[toriel_current_point]
                toriel_x, toriel_y = next_target["x"], next_target["y"]

                if next_target["wait"]:
                    toriel_state = "waiting"
                else:
                    toriel_state = "walking"

            if toriel_state == "waiting":
                can_move = True
                if toriel_current_point in [21, 22, 23, 36, 46, 48, 50, 51, 52, 53, 54, 55, 56, 65, 66, 67]:
                    toriel_animation_frame = 0
                    toriel_direction = "left"
                elif toriel_current_point in [73, 74, 75, 76]:
                    toriel_animation_frame = 0
                    toriel_direction = "right"
                elif toriel_current_point in [77, 78, 79, 80]:
                    toriel_animation_frame = 0
                    toriel_direction = "up"
                else:
                    toriel_animation_frame = 0
                    toriel_direction = "down"

                if -2660 <= player_map_y <= -2650:
                    toriel_state = "walking"

                player_screen_pos = (player_x, player_y)
                toriel_screen_pos = (toriel_x - camera_offset_x, toriel_y - camera_offset_y)
                if is_in_interaction_range(player_screen_pos, toriel_screen_pos, interaction_range + 30):
                    if toriel_current_point < len(toriel_path) - 1:
                        if toriel_current_point == 22:
                            if tumbler1 and tumbler2:
                                toriel_state = "walking"
                        elif toriel_current_point == 27:
                            if score == 2 or mercy == 1:
                                toriel_state = "walking"
                        else:
                            toriel_state = "walking"

            if toriel_current_point == 37 and not handholding_active:
                handholding_active = True
                player_map_x, player_map_y = -10000, -10000
                current_toriel_sprites = toriel_handholding_sprites

            if toriel_current_point == 45 and handholding_active:
                handholding_active = False
                current_toriel_sprites = toriel_sprites
                player_map_x, player_map_y = 9470, -6510

            if toriel_current_point == 68 and not handholding_active:
                handholding_active = True
                player_map_x, player_map_y = -10000, -10000
                current_toriel_sprites = toriel_handholding_sprites

            if toriel_current_point == 69 and handholding_active:
                handholding_active = False
                current_toriel_sprites = toriel_sprites
                player_map_x, player_map_y = 48080, -11035

            if toriel_visible and toriel_state != "hidden" or handholding_active:
                toriel_screen_x = toriel_x - camera_offset_x
                toriel_screen_y = toriel_y - camera_offset_y

                current_sprite = current_toriel_sprites[toriel_direction][toriel_animation_frame]

                screen.blit(current_sprite,
                            (toriel_screen_x - current_sprite.get_width() // 2,
                             toriel_screen_y - current_sprite.get_height() // 2))
        
        # Draw dummy
        if score < 2:
            screen.blit(load_enemies("dummy_world"),
                        (dummy_pos[0] - camera_offset_x, dummy_pos[1] - camera_offset_y))

        # Draw ruins3 items
        if not tumbler1:
            screen.blit(tumbler_img, (3825 - camera_offset_x, -5215 - camera_offset_y))
        if tumbler1:
            screen.blit(tumbler_img_rotate, (3825 - camera_offset_x, -5215 - camera_offset_y))
        if not tumbler2:
            screen.blit(tumbler_img, (4490 - camera_offset_x, -5215 - camera_offset_y))
        if tumbler2:
            screen.blit(tumbler_img_rotate, (4490 - camera_offset_x, -5215 - camera_offset_y))

        # Check for interaction with tumblers
        if (is_in_interaction_range((player_map_x, player_map_y), (3825, -5215),
                                    interaction_range) and (keys[pygame.K_RETURN] or keys[pygame.K_z])):
            tumbler1 = True
        if (is_in_interaction_range((player_map_x, player_map_y), (4490, -5215),
                                    interaction_range) and (keys[pygame.K_RETURN] or keys[pygame.K_z])):
            tumbler2 = True

        # Check for interaction with dummy
        if (is_in_interaction_range(player_screen_pos,
                                    (dummy_pos[0] - camera_offset_x, dummy_pos[1] - camera_offset_y),
                                    interaction_range) and (keys[pygame.K_RETURN] or keys[pygame.K_z])):
            if player_counter == 1:
                fight_start.play()
                standard = False
                dummy = True

        # Check for interaction with froggit1
        if player_map_x > 7400 and player_counter == 2:
            fight_start.play()
            standard = False
            froggit1 = True
            toriel_battle_pos_x, toriel_battle_pos_y = 1600, 80
            action = 1
            menu = True
            b = 0

        # Draw column in ruins 6
        screen.blit(column_image, (18428 - camera_offset_x, -6670 - camera_offset_y))

        # Draw froggit in ruins 7
        if ruins_genocide_counter < 22:
            screen.blit(froggit_map_image, (20310 - camera_offset_x, -6530 - camera_offset_y))

        # Stone on the map
        screen.blit(stone, (stone_map_x - camera_offset_x, stone_map_y - camera_offset_y))
        if player_map_x == stone_map_x - 65 and -5425 < player_map_y < -5320:
            stone_map_x = min(25292, stone_map_x + 5)

        if stone_map_x != 25292:
            player_map_x = min(25425, player_map_x)
            screen.blit(opened_spike, (25490 - camera_offset_x, -5541 - camera_offset_y))
            screen.blit(opened_spike, (25490 - camera_offset_x, -5474 - camera_offset_y))
            screen.blit(opened_spike, (25490 - camera_offset_x, -5407 - camera_offset_y))
            screen.blit(opened_spike, (25490 - camera_offset_x, -5340 - camera_offset_y))
            screen.blit(opened_spike, (25490 - camera_offset_x, -5273 - camera_offset_y))
            screen.blit(opened_spike, (25490 - camera_offset_x, -5206 - camera_offset_y))

        if player_map_x >= 24730 and toriel_calls_counter == 0:
            can_move = False
            can_monster_attack = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, toriel_call_mes_1)

            if dialogue_completed:
                toffee_or_cinnamon = True

            screen.blit(load_enemies("toriel_talking_box"), (150, 580))
            draw_text(typing_text, 50, WHITE, 340, 560)

        if toffee_or_cinnamon:
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            screen.blit(load_enemies("toriel_talking_box"), (150, 580))
            draw_text("* Корица или ириски?", 50, WHITE, 340, 560)
            draw_text("Корица", 50, WHITE, 500, 680)
            draw_text("Ириски", 50, WHITE, 840, 680)

            if toffee_or_cinnamon_action == 1:
                screen.blit(heart_image, (440, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            toffee_or_cinnamon_action += 1
                        elif event.key == pygame.K_RETURN:
                            toffee_or_cinnamon_choice = 1
                            toriel_calls_counter = 1
                            can_move = True
                            can_monster_attack = True
                            toffee_or_cinnamon = False
                            typing_text = ""

            if toffee_or_cinnamon_action == 2:
                screen.blit(heart_image, (780, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_a:
                            toffee_or_cinnamon_action -= 1
                        elif event.key == pygame.K_RETURN:
                            toffee_or_cinnamon_choice = 2
                            toriel_calls_counter = 1
                            can_move = True
                            can_monster_attack = True
                            toffee_or_cinnamon = False
                            typing_text = ""

        if toffee_or_cinnamon_choice != 0 and toriel_calls_counter == 1:
            can_move = False
            can_monster_attack = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, toriel_call_mes_2)

            if dialogue_completed:
                toriel_calls_counter = 2
                can_move = True
                can_monster_attack = True

            screen.blit(load_enemies("toriel_talking_box"), (150, 580))
            draw_text(typing_text, 50, WHITE, 340, 560)

        if player_map_x >= 25000 and toriel_calls_counter == 2:
            can_move = False
            can_monster_attack = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            if toffee_or_cinnamon_choice == 1:
                dialogue_completed = update_typing_text_with_delay(delta_time, toriel_call_mes_cinnamon)
            if toffee_or_cinnamon_choice == 2:
                dialogue_completed = update_typing_text_with_delay(delta_time, toriel_call_mes_toffee)

            if dialogue_completed:
                toriel_calls_counter = 3
                can_move = True
                can_monster_attack = True

            screen.blit(load_enemies("toriel_talking_box"), (150, 580))
            draw_text(typing_text, 50, WHITE, 340, 560)

        if player_map_x >= 25810 and toriel_calls_counter == 3:
            can_move = False
            can_monster_attack = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, toriel_call_mes_3)

            if dialogue_completed:
                toriel_calls_counter = 4
                can_move = True
                can_monster_attack = True

            screen.blit(load_enemies("toriel_talking_box"), (150, 580))
            draw_text(typing_text, 50, WHITE, 340, 560)

        # Falling into the flowers
        if 28295 <= player_map_x <= 28325 and -5400 >= player_map_y >= -5420:
            heaps["heap1"] = True
        if 28325 <= player_map_x <= 28385 and -5400 >= player_map_y >= -5420:
            heaps["heap2"] = True
        if 28385 <= player_map_x <= 28445 and -5400 >= player_map_y >= -5420:
            heaps["heap3"] = True
        if 28445 <= player_map_x <= 28505 and -5400 >= player_map_y >= -5420:
            heaps["heap4"] = True
        if 28490 <= player_map_x <= 28510 and -5270 >= player_map_y >= -5340:
            heaps["heap5"] = True
        if 28490 <= player_map_x <= 28510 and -5204 >= player_map_y >= -5270:
            heaps["heap6"] = True
        if 28490 <= player_map_x <= 28510 and -5138 >= player_map_y >= -5204:
            heaps["heap7"] = True
        if 28490 <= player_map_x <= 28510 and -5072 >= player_map_y >= -5138:
            heaps["heap8"] = True
        if 28490 <= player_map_x <= 28510 and -5006 >= player_map_y >= -5072:
            heaps["heap9"] = True
        if 28490 <= player_map_x <= 28510 and -4940 >= player_map_y >= -5006:
            heaps["heap10"] = True
        if 28490 <= player_map_x <= 28510 and -4674 >= player_map_y >= -4940:
            heaps["heap11"] = True
        if 28660 <= player_map_x <= 28730 and -5204 >= player_map_y >= -5270:
            heaps["heap12"] = True
        if 28660 <= player_map_x <= 28730 and -5138 >= player_map_y >= -5204:
            heaps["heap13"] = True
        if 28660 <= player_map_x <= 28730 and -5072 >= player_map_y >= -5138:
            heaps["heap14"] = True
        if 28660 <= player_map_x <= 28730 and -4975 >= player_map_y >= -5072:
            heaps["heap15"] = True
        if 28660 <= player_map_x <= 28730 and -4940 >= player_map_y >= -4975:
            heaps["heap16"] = True
        if 28870 <= player_map_x <= 28940 and -5006 >= player_map_y >= -5072:
            heaps["heap17"] = True
        if 28870 <= player_map_x <= 28940 and -4940 >= player_map_y >= -5006:
            heaps["heap18"] = True
        if 28870 <= player_map_x <= 28940 and -4674 >= player_map_y >= -4940:
            heaps["heap19"] = True
        if 29060 <= player_map_x <= 29080 and -5204 >= player_map_y >= -5270:
            heaps["heap20"] = True
        if 29060 <= player_map_x <= 29080 and -5138 >= player_map_y >= -5204:
            heaps["heap21"] = True
        if 29060 <= player_map_x <= 29080 and -5072 >= player_map_y >= -5138:
            heaps["heap22"] = True
        if 29060 <= player_map_x <= 29080 and -4975 >= player_map_y >= -5072:
            heaps["heap23"] = True
        if 29160 <= player_map_x <= 29180 and -5072 >= player_map_y >= -5138:
            heaps["heap24"] = True
        if 29160 <= player_map_x <= 29180 and -4975 >= player_map_y >= -5072:
            heaps["heap25"] = True
        if 29180 <= player_map_x <= 29240 and -5138 >= player_map_y >= -5204:
            heaps["heap26"] = True

        if heaps["heap1"]:
            screen.blit(heap, (28294 - camera_offset_x, -5337 - camera_offset_y))
        if heaps["heap2"]:
            screen.blit(heap, (28360 - camera_offset_x, -5337 - camera_offset_y))
        if heaps["heap3"]:
            screen.blit(heap, (28426 - camera_offset_x, -5337 - camera_offset_y))
        if heaps["heap4"]:
            screen.blit(heap, (28492 - camera_offset_x, -5337 - camera_offset_y))
        if heaps["heap5"]:
            screen.blit(heap, (28492 - camera_offset_x, -5271 - camera_offset_y))
        if heaps["heap6"]:
            screen.blit(heap, (28492 - camera_offset_x, -5205 - camera_offset_y))
        if heaps["heap7"]:
            screen.blit(heap, (28492 - camera_offset_x, -5139 - camera_offset_y))
        if heaps["heap8"]:
            screen.blit(heap, (28492 - camera_offset_x, -5073 - camera_offset_y))
        if heaps["heap9"]:
            screen.blit(heap, (28492 - camera_offset_x, -5007 - camera_offset_y))
        if heaps["heap10"]:
            screen.blit(heap, (28492 - camera_offset_x, -4941 - camera_offset_y))
        if heaps["heap11"]:
            screen.blit(heap, (28492 - camera_offset_x, -4875 - camera_offset_y))
        if heaps["heap12"]:
            screen.blit(heap, (28691 - camera_offset_x, -5205 - camera_offset_y))
        if heaps["heap13"]:
            screen.blit(heap, (28691 - camera_offset_x, -5139 - camera_offset_y))
        if heaps["heap14"]:
            screen.blit(heap, (28691 - camera_offset_x, -5073 - camera_offset_y))
        if heaps["heap15"]:
            screen.blit(heap, (28691 - camera_offset_x, -5007 - camera_offset_y))
        if heaps["heap16"]:
            screen.blit(heap, (28691 - camera_offset_x, -4941 - camera_offset_y))
        if heaps["heap17"]:
            screen.blit(heap, (28890 - camera_offset_x, -5007 - camera_offset_y))
        if heaps["heap18"]:
            screen.blit(heap, (28890 - camera_offset_x, -4941 - camera_offset_y))
        if heaps["heap19"]:
            screen.blit(heap, (28890 - camera_offset_x, -4875 - camera_offset_y))
        if heaps["heap20"]:
            screen.blit(heap, (29089 - camera_offset_x, -5205 - camera_offset_y))
        if heaps["heap21"]:
            screen.blit(heap, (29089 - camera_offset_x, -5139 - camera_offset_y))
        if heaps["heap22"]:
            screen.blit(heap, (29089 - camera_offset_x, -5073 - camera_offset_y))
        if heaps["heap23"]:
            screen.blit(heap, (29089 - camera_offset_x, -5007 - camera_offset_y))
        if heaps["heap24"]:
            screen.blit(heap, (29152 - camera_offset_x, -5073 - camera_offset_y))
        if heaps["heap25"]:
            screen.blit(heap, (29152 - camera_offset_x, -5007 - camera_offset_y))
        if heaps["heap26"]:
            screen.blit(heap, (29218 - camera_offset_x, -5139 - camera_offset_y))

        # ruins 14 spikes
        if ruins_14_flag:
            screen.blit(spikes_ruins_14, (31825 - camera_offset_x, -5085 - camera_offset_y))
            player_map_x = min(31760, player_map_x)

        # Stone on the ruins14 map
        screen.blit(stone, (stone_map_x_14_1 - camera_offset_x, stone_map_y_14_1 - camera_offset_y))
        if player_map_x == stone_map_x_14_1 - 65 and -5270 < player_map_y < -5150:
            stone_map_x_14_1 = min(31493, stone_map_x_14_1 + 5)

        screen.blit(stone, (stone_map_x_14_2 - camera_offset_x, stone_map_y_14_2 - camera_offset_y))
        if player_map_x == stone_map_x_14_2 - 65 and -5120 < player_map_y < -5000:
            stone_map_x_14_2 = min(31493, stone_map_x_14_2 + 5)

        screen.blit(stone, (stone_map_x_14_3 - camera_offset_x, stone_map_y_14_3 - camera_offset_y))
        if player_map_x == stone_map_x_14_3 - 65 and -4970 < player_map_y < -4850 and stone_14_3_move == 1:
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, stone_mes_1)

            if dialogue_completed:
                stone_moving = True

            draw_text(typing_text, 50, WHITE, 300, 560)
        if player_map_x == stone_map_x_14_3 - 65 and -4970 < player_map_y < -4850 and stone_14_3_move == 2:
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, stone_mes_2)

            if dialogue_completed:
                stone_moving = True

            draw_text(typing_text, 50, WHITE, 300, 560)
        if 31250 < player_map_x < 31350 and player_map_y == -5020 and stone_14_3_move == 3 and not stone_moving:
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, stone_mes_3)

            if dialogue_completed:
                stone_moving = True

            draw_text(typing_text, 50, WHITE, 300, 560)
        if player_map_x == stone_map_x_14_3 - 65 and -4970 < player_map_y < -4850 and stone_14_3_move == 6:
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, stone_mes_4)

            if dialogue_completed:
                stone_moving = True

            draw_text(typing_text, 50, WHITE, 300, 560)

        if stone_moving:
            if stone_14_3_move == 1:
                stone_map_x_14_3 = min(31290, stone_map_x_14_3 + 5)
                if stone_map_x_14_3 == 31290:
                    stone_14_3_move = 2
                    stone_moving = False

            if stone_14_3_move == 2:
                stone_map_y_14_3 = max(-4920, stone_map_y_14_3 - 5)
                if stone_map_y_14_3 == -4920:
                    stone_14_3_move = 3
                    stone_moving = False

            if stone_14_3_move == 3:
                stone_map_y_14_3 = min(-4895, stone_map_y_14_3 + 5)
                if stone_map_y_14_3 == -4895:
                    stone_map_x_14_3 = min(31493, stone_map_x_14_3 + 5)
                    if stone_map_x_14_3 == 31493:
                        stone_14_3_move = 4
                        ruins_14_flag = False
                        stone_moving = False

            if stone_14_3_move == 5:
                stone_map_x_14_3 = max(31400, stone_map_x_14_3 - 5)
                if stone_map_x_14_3 == 31400:
                    stone_14_3_move = 6
                    stone_moving = False

            if stone_14_3_move == 6:
                stone_map_x_14_3 = min(31493, stone_map_x_14_3 + 5)
                if stone_map_x_14_3 == 31493:
                    stone_14_3_move = 7
                    ruins_14_flag = False
                    stone_moving = False

        if player_map_x > 31700 and stone_14_3_move == 4:
            stone_14_3_move = 5
            ruins_14_flag = True
            stone_moving = True

        # Ruins 16 (napstablook)
        if ruins_genocide_counter < 22 and not napstablook_ended and not napstablook_dead:
            screen.blit(load_enemies("napstablook_world"), (35952 - camera_offset_x, -5090 - camera_offset_y))
            if 35880 <= player_map_x <= 35900:
                can_move = False
                pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
                pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
                delta_time = clock.tick(60) / 1000.0
                dialogue_completed = update_typing_text_with_delay(delta_time, napstablook_mes_1)

                if dialogue_completed:
                    napstablook_choice = True
                    player_map_x -= 50

                draw_text(typing_text, 50, WHITE, 160, 560)

        if napstablook_choice and not napstablook_dead:
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            draw_text("* Подвинуть его силой?", 50, WHITE, 160, 560)
            draw_text("Да", 50, WHITE, 500, 680)
            draw_text("Нет", 50, WHITE, 840, 680)

            if napstablook_choice_action == 1:
                screen.blit(heart_image, (440, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            napstablook_choice_action += 1
                        elif event.key == pygame.K_RETURN:
                            player_map_x -= 50
                            standard = False
                            napstablook = True

            if napstablook_choice_action == 2:
                screen.blit(heart_image, (780, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_a:
                            napstablook_choice_action -= 1
                        elif event.key == pygame.K_RETURN:
                            player_map_x -= 50
                            napstablook_choice = False
                            typing_text = ""

        if napstablook_mercy_end and not napstablook_dead:
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, napstablook_pacifist_mes)

            if dialogue_completed:
                napstablook_dead = True
                napstablook_ended = True
                napstablook_mercy_end = False
                can_move = True

            draw_text(typing_text, 50, WHITE, 160, 560)

        # Ruins 17 (spiders)
        if (is_in_interaction_range((player_map_x, player_map_y), (37900, -5205), interaction_range)
                and keys[pygame.K_z] and not spider_shop1):
            spider_shop1 = True

        if spider_shop1:
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            draw_text("* Оставить 7М в паутине?", 50, WHITE, 160, 560)
            draw_text("Да", 50, WHITE, 500, 680)
            draw_text("Нет", 50, WHITE, 840, 680)
            pygame.draw.rect(screen, BLACK, (1000, 350, 400, 150), 0)
            pygame.draw.rect(screen, WHITE, (1000, 350, 400, 150), 10)
            draw_text(f"$ - {money}М", 40, WHITE, 1040, 370)
            draw_text(f"МЕСТО - {len(inventory)}/8", 40, WHITE, 1040, 430)

            if spider_shop_choice == 1:
                screen.blit(heart_image, (440, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            spider_shop_choice += 1
                        elif event.key == pygame.K_RETURN:
                            spider_shop1 = False
                            if money < 7:
                                not_enough_money = True
                            elif len(inventory) == 8:
                                not_enough_space = True
                            else:
                                spider_bought_1 = True

            if spider_shop_choice == 2:
                screen.blit(heart_image, (780, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_a:
                            spider_shop_choice -= 1
                        elif event.key == pygame.K_RETURN:
                            spider_shop_choice = 1
                            spider_shop1 = False
                            can_move = True

        if (is_in_interaction_range((player_map_x, player_map_y), (38110, -5210), interaction_range)
                and keys[pygame.K_z] and not spider_shop2):
            spider_shop2 = True

        if spider_shop2:
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            draw_text("* Оставить 18М в паутине?", 50, WHITE, 160, 560)
            draw_text("Да", 50, WHITE, 500, 680)
            draw_text("Нет", 50, WHITE, 840, 680)
            pygame.draw.rect(screen, BLACK, (1000, 350, 400, 150), 0)
            pygame.draw.rect(screen, WHITE, (1000, 350, 400, 150), 10)
            draw_text(f"$ - {money}М", 40, WHITE, 1040, 370)
            draw_text(f"МЕСТО - {len(inventory)}/8", 40, WHITE, 1040, 430)

            if spider_shop_choice == 1:
                screen.blit(heart_image, (440, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            spider_shop_choice += 1
                        elif event.key == pygame.K_RETURN:
                            spider_shop2 = False
                            if money < 18:
                                not_enough_money = True
                            elif len(inventory) == 8:
                                not_enough_space = True
                            else:
                                spider_bought_2 = True

            if spider_shop_choice == 2:
                screen.blit(heart_image, (780, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_a:
                            spider_shop_choice -= 1
                        elif event.key == pygame.K_RETURN:
                            spider_shop_choice = 1
                            spider_shop2 = False
                            can_move = True

        if not_enough_money:
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, ["* У вас недостаточно монет."])

            if dialogue_completed:
                can_move = True
                not_enough_money = False

            draw_text(typing_text, 50, WHITE, 160, 560)

        if not_enough_space:
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, ["* У вас недостаточно места."])

            if dialogue_completed:
                can_move = True
                not_enough_space = False

            draw_text(typing_text, 50, WHITE, 160, 560)

        if spider_bought_1:
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, ["* Вы купили паучий пончик."])

            if dialogue_completed:
                can_move = True
                spider_bought_1 = False
                money -= 7
                add_item_to_inventory(inventory, "Паучпончик", "food", 12, 1)

            draw_text(typing_text, 50, WHITE, 160, 560)

        if spider_bought_2:
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, ["* Вы купили паучий сидр."])

            if dialogue_completed:
                can_move = True
                spider_bought_2 = False
                money -= 18
                add_item_to_inventory(inventory, "Паучсидр", "food", 24, 1)

            draw_text(typing_text, 50, WHITE, 160, 560)

        # Ruins 18 (three Froggit)
        if ruins_genocide_counter < 22:
            screen.blit(froggit_map_image, (37520 - camera_offset_x, -6510 - camera_offset_y))
        if ruins_genocide_counter < 22:
            screen.blit(froggit_map_image, (37950 - camera_offset_x, -6510 - camera_offset_y))
        if ruins_genocide_counter < 22:
            screen.blit(froggit_map_image, (38380 - camera_offset_x, -6510 - camera_offset_y))

        # Ruins 25 (froggit near knife)
        if ruins_genocide_counter < 22:
            screen.blit(froggit_map_image, (47910 - camera_offset_x, -7060 - camera_offset_y))

        # Toriel call at ruins 18
        if player_map_x >= 38540 and not toriel_call_ruins18:
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, call_ruins_18)

            if dialogue_completed:
                toriel_call_ruins18 = True
                can_move = True

            screen.blit(load_enemies("toriel_talking_box"), (150, 580))
            draw_text(typing_text, 50, WHITE, 340, 560)

        # Falling in ruins 18
        if 39675 <= player_map_x <= 39745 and -6335 >= player_map_y >= -6430:
            heaps2["heap1"] = True
        if 40065 <= player_map_x <= 40135 and -6335 >= player_map_y >= -6430:
            heaps2["heap2"] = True
        if 40455 <= player_map_x <= 40525 and -6335 >= player_map_y >= -6430:
            heaps2["heap3"] = True
        if 39675 <= player_map_x <= 39745 and -5945 >= player_map_y >= -6040:
            heaps2["heap4"] = True
        if 40065 <= player_map_x <= 40135 and -5945 >= player_map_y >= -6040:
            heaps2["heap5"] = True
        if 40455 <= player_map_x <= 40525 and -5945 >= player_map_y >= -6040:
            heaps2["heap6"] = True

        if heaps2["heap1"]:
            screen.blit(heap, (39692 - camera_offset_x, -6354 - camera_offset_y))
        if heaps2["heap2"]:
            screen.blit(heap, (40082 - camera_offset_x, -6354 - camera_offset_y))
        if heaps2["heap3"]:
            screen.blit(heap, (40472 - camera_offset_x, -6354 - camera_offset_y))
        if heaps2["heap4"]:
            screen.blit(heap, (39692 - camera_offset_x, -5964 - camera_offset_y))
        if heaps2["heap5"]:
            screen.blit(heap, (40082 - camera_offset_x, -5964 - camera_offset_y))
        if heaps2["heap6"]:
            screen.blit(heap, (40472 - camera_offset_x, -5964 - camera_offset_y))

        # Ribbon

        if ribbon_visible and not check_item_exists(inventory, "Выцветшая Лента"):
            screen.blit(ribbon, (39410 - camera_offset_x, -4870 - camera_offset_y))

        if (is_in_interaction_range((player_map_x, player_map_y), (39430, -4925), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not ribbon_taken and ribbon_visible):
            ribbon_taken = True
        if is_in_interaction_range((player_map_x, player_map_y), (39430, -4925), interaction_range) and ribbon_taken:
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, ["* Вы нашли Выцветшую Ленту."])

            if dialogue_completed:
                can_move = True
                ribbon_visible = False
                ribbon_taken = False
                add_item_to_inventory(inventory, "Выцветшая Лента", "armor", 3, 1)

            draw_text(typing_text, 50, WHITE, 160, 560)

        # Knife

        if knife_visible and not check_item_exists(inventory, "Игруш. Нож"):
            screen.blit(knife_img, (47760 - camera_offset_x, -7945 - camera_offset_y))

        if (is_in_interaction_range((player_map_x, player_map_y), (47780, -7985), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not knife_taken and knife_visible):
            knife_taken = True
        if is_in_interaction_range((player_map_x, player_map_y), (47780, -7985), interaction_range) and knife_taken:
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, ["* Вы нашли Игрушечный Нож."])

            if dialogue_completed:
                can_move = True
                knife_visible = False
                knife_taken = False
                add_item_to_inventory(inventory, "Игруш. Нож.", "weapon", 3, 1)

            draw_text(typing_text, 50, WHITE, 160, 560)

        # Pie

        if pie_visible and not check_item_exists(inventory, "Ирисковый пирог"):
            screen.blit(pie_slice, (48160 - camera_offset_x, -12125 - camera_offset_y))

        if (is_in_interaction_range((player_map_x, player_map_y), (48160, -12125), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not pie_taken and pie_visible):
            pie_taken = True
        if is_in_interaction_range((player_map_x, player_map_y), (48160, -12125), interaction_range) and pie_taken:
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, ["* Вы нашли Ирисковый Пирог."])
        
            if dialogue_completed:
                can_move = True
                pie_visible = False
                pie_taken = False
                add_item_to_inventory(inventory, "Ирисковый пирог", "food", player_hp, 1)
        
            draw_text(typing_text, 50, WHITE, 160, 560)

        if player_map_x >= map_spawn_start_x and ruins_spawn_ticker is None and can_monster_attack and player_map_x < 45600:
            ruins_spawn_ticker = time.time()
            if not monster_chosen:
                if player_map_x > 27500:
                    monster_attacking = random.choice([1, 2, 3])
                else:
                    monster_attacking = random.choice([1, 2])
                monster_chosen = True
                if monster_attacking == 3 and random.random() >= 0.7:
                    is_migosp = True

        if ruins_spawn_ticker is not None and time.time() >= ruins_spawn_ticker + (ruins_spawn_start + ruins_spawn_mlt) and can_monster_attack and player_map_x < 45600 and 1 == 0: # TODO: убрать 1 == 0
            fight_start.play()
            standard = False
            if ruins_genocide_counter == 22:
                but_noone_comes = True
            else:
                if monster_attacking == 1:
                    froggit = True
                if monster_attacking == 2:
                    whimsun = True
                if monster_attacking == 3:
                    moldsmal = True
            action = 1
            menu = True
            b = 0
            ruins_spawn_ticker = None
            ruins_spawn_mlt += 10
            monster_chosen = False

        # Interaction with info tables
        if (is_in_interaction_range((player_map_x, player_map_y), (2840, -4000), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
            info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (2840, -4000), interaction_range)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, info_table_1)

            if dialogue_completed:
                can_move = True
                info_state = False

            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (3000, -5000), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
            info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (3000, -5000), interaction_range)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, info_table_2)

            if dialogue_completed:
                can_move = True
                info_state = False

            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (2900, -5200), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
            info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (2900, -5200), interaction_range)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, info_table_3)

            if dialogue_completed:
                can_move = True
                info_state = False

            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (7690, -6320), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
            info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (7690, -6320), interaction_range)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, info_table_4)

            if dialogue_completed:
                can_move = True
                info_state = False

            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (20310, -6530), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state and ruins_genocide_counter < 22):
            info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (20310, -6530), interaction_range)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, froggit_map_mes)

            if dialogue_completed:
                can_move = True
                info_state = False

            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (25035, -5600), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
            info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (25035, -5600), interaction_range)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, info_table_5)

            if dialogue_completed:
                can_move = True
                info_state = False

            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (29020, -5290), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
            info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (29020, -5290), interaction_range)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, info_table_6)

            if dialogue_completed:
                can_move = True
                info_state = False

            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (29030, -3480), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
            info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (29030, -3480), interaction_range)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, info_table_7)

            if dialogue_completed:
                can_move = True
                info_state = False

            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (34105, -4970), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
            info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (34105, -4970), interaction_range)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, info_cheese)

            if dialogue_completed:
                can_move = True
                info_state = False

            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (37995, -5085), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
            info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (37995, -5085), interaction_range)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, info_table_8)

            if dialogue_completed:
                can_move = True
                info_state = False

            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (37235, -6485), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
            info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (37235, -6485), interaction_range)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, info_table_9)

            if dialogue_completed:
                can_move = True
                info_state = False

            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (39155, -6485), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
            info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (39155, -6485), interaction_range)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, info_table_10)

            if dialogue_completed:
                can_move = True
                info_state = False

            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (37520, -6510), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
            info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (37520, -6510), interaction_range)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, info_froggit_1)

            if dialogue_completed:
                can_move = True
                info_state = False

            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (37950, -6510), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
            info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (37950, -6510), interaction_range)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, info_froggit_2)

            if dialogue_completed:
                can_move = True
                info_state = False

            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (37730, -6625), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
            info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (37730, -6625), interaction_range)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, mini_froggit)

            if dialogue_completed:
                can_move = True
                info_state = False

            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (38380, -6510), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not froggit_first and not stop_froggit_1):
            froggit_first = True
        if (is_in_interaction_range((player_map_x, player_map_y), (38380, -6510), interaction_range)
                and froggit_first):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, info_froggit_3_start)

            if dialogue_completed:
                froggit_first_choice = True
                froggit_first = False
                stop_froggit_1 = True

            draw_text(typing_text, 50, WHITE, 160, 560)

        if froggit_first_choice:
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            draw_text("* (Что ты об этом думаешь?)", 50, WHITE, 160, 560)
            draw_text("Полезно", 50, WHITE, 500, 680)
            draw_text("Глупо", 50, WHITE, 840, 680)

            if info_froggit_choice_action == 1:
                screen.blit(heart_image, (440, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            info_froggit_choice_action += 1
                        elif event.key == pygame.K_RETURN:
                            froggit_is_useful = True
                            froggit_first_choice = False

            if info_froggit_choice_action == 2:
                screen.blit(heart_image, (780, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_a:
                            info_froggit_choice_action -= 1
                        elif event.key == pygame.K_RETURN:
                            info_froggit_choice_action = 1
                            froggit_is_dump = True
                            froggit_first_choice = False

        if froggit_is_useful:
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, info_froggit_3_useful)

            if dialogue_completed:
                can_move = True
                froggit_is_useful = False
                yellow_text = True

            draw_text(typing_text, 50, WHITE, 160, 560)

        if froggit_is_dump:
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, info_froggit_3_dump)

            if dialogue_completed:
                froggit_second_choice = True
                froggit_is_dump = False

            draw_text(typing_text, 50, WHITE, 160, 560)

        if froggit_second_choice:
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            draw_text("Оставить\nЖёлтые\nИмена", 50, YELLOW, 500, 560)
            draw_text("Никаких\nЖёлтых\nИмен", 50, WHITE, 840, 560)

            if info_froggit_choice_action == 1:
                screen.blit(heart_image, (440, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            info_froggit_choice_action += 1
                        elif event.key == pygame.K_RETURN:
                            froggit_is_stay = True
                            can_move = True
                            froggit_second_choice = False
                            yellow_text = True

            if info_froggit_choice_action == 2:
                screen.blit(heart_image, (780, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_a:
                            info_froggit_choice_action -= 1
                        elif event.key == pygame.K_RETURN:
                            info_froggit_choice_action = 1
                            froggit_is_left = True
                            can_move = True
                            froggit_second_choice = False
                            yellow_text = False

        if (is_in_interaction_range((player_map_x, player_map_y), (38380, -6510), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not froggit_second
                and (froggit_is_stay or froggit_is_left) and not stop_froggit_2):
            froggit_second = True
        if (is_in_interaction_range((player_map_x, player_map_y), (38380, -6510), interaction_range)
                and froggit_second):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, info_froggit_3_again)

            if dialogue_completed:
                froggit_third_choice = True
                froggit_second = False
                stop_froggit_2 = True

            draw_text(typing_text, 50, WHITE, 160, 560)

        if froggit_third_choice:
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            draw_text("Всё\nсупер", 50, WHITE, 500, 620)
            draw_text("Верни\nих", 50, WHITE, 840, 620)

            if info_froggit_choice_action == 1:
                screen.blit(heart_image, (440, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            info_froggit_choice_action += 1
                        elif event.key == pygame.K_RETURN:
                            froggit_is_super = True
                            froggit_third_choice = False
                            yellow_text = False

            if info_froggit_choice_action == 2:
                screen.blit(heart_image, (780, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_a:
                            info_froggit_choice_action -= 1
                        elif event.key == pygame.K_RETURN:
                            info_froggit_choice_action = 1
                            froggit_is_back = True
                            froggit_third_choice = False
                            pink_text = True

        if froggit_is_super:
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, info_froggit_3_super)

            if dialogue_completed:
                can_move = True
                froggit_is_super = False

            draw_text(typing_text, 50, WHITE, 160, 560)

        if froggit_is_back:
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, info_froggit_3_back)

            if dialogue_completed:
                can_move = True
                froggit_is_back = False

            draw_text(typing_text, 50, WHITE, 160, 560)

        if napst_ruins18_visible:
            screen.blit(napst_ruins_18, (40205 - camera_offset_x, -4870 - camera_offset_y))
        
        if (is_in_interaction_range((player_map_x, player_map_y), (40245, -4975), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not napst_ruins18_start and napst_ruins18_visible):
            napst_ruins18_start = True
        
        if is_in_interaction_range((player_map_x, player_map_y), (40245, -4975), interaction_range) and napst_ruins18_start: 
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, napst_ruins18_dialogue)

            if dialogue_completed:
                can_move = True
                napst_ruins18_visible = False
                napst_ruins18_start = False

            draw_text(typing_text, 50, WHITE, 160, 560)

        if tumbler_ruins_18:
            screen.blit(tumbler_ruins18_img, (40107 - camera_offset_x, -5469 - camera_offset_y))
            screen.blit(spike, (40816 - camera_offset_x, -6225 - camera_offset_y))
            screen.blit(spike, (40816 - camera_offset_x, -6163 - camera_offset_y))

        # Check for interaction with tumbler
        if (is_in_interaction_range((player_map_x, player_map_y), (40110, -5470),
                                    interaction_range) and (keys[pygame.K_RETURN] or keys[pygame.K_z])):
            tumbler_ruins_18 = True

        if player_map_x >= 40750 and not tumbler_ruins_18 and -6100 >= player_map_y >= -6400:
            player_map_x = min(player_map_x, 40750)

        if ruins_genocide_counter < 22 and not vegetoid_ended1:
            screen.blit(load_enemies("vegetoid_world"), (39560 - camera_offset_x, -5335 - camera_offset_y))
            if is_in_interaction_range((player_map_x, player_map_y), (39560, -5335), interaction_range) and (keys[pygame.K_RETURN] or keys[pygame.K_z]):
                if random.random() >= 0.7:
                    is_migosp = True
                standard = False
                vegetoid = True
                is_first_vegetoid = True

        if ruins_genocide_counter < 22 and not vegetoid_ended2:
            screen.blit(load_enemies("vegetoid_world"), (40820 - camera_offset_x, -4905 - camera_offset_y))
            if is_in_interaction_range((player_map_x, player_map_y), (40820, -4905), interaction_range) and (keys[pygame.K_RETURN] or keys[pygame.K_z]):
                if random.random() >= 0.7:
                    is_migosp = True
                standard = False
                vegetoid = True
                is_second_vegetoid = True

        # Check for interaction with save zone 1 (ruins)
        if (is_in_interaction_range(player_screen_pos, (save1_screen_x, save1_screen_y), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and save_action == 0):
            current_save = "Руины - Вход"
            save_begins = True
        if (is_in_interaction_range(player_screen_pos, (save1_screen_x, save1_screen_y), interaction_range)
                and save_begins):
            save_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, save_mes_1)

            if dialogue_completed:
                save_action = 1
                save = True
                save_begins = False

            draw_text(typing_text, 50, WHITE, 160, 560)

        # Check for interaction with save zone 2 (flowers)
        if (is_in_interaction_range((player_map_x, player_map_y), (20700, -6365), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and save_action == 0):
            current_save = "Руины - Кучка Листьев"
            save_begins = True
        if (is_in_interaction_range((player_map_x, player_map_y), (20700, -6365), interaction_range)
                and save_begins):
            save_move = False
            can_monster_attack = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, save_mes_2)

            if dialogue_completed:
                save_action = 1
                save = True
                save_begins = False

            draw_text(typing_text, 50, WHITE, 160, 560)

        # Check for interaction with save zone 3 (cheese)
        if (is_in_interaction_range((player_map_x, player_map_y), (33865, -4985), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and save_action == 0):
            current_save = "Руины - Мышиная Нора"
            save_begins = True
        if (is_in_interaction_range((player_map_x, player_map_y), (33865, -4985), interaction_range)
                and save_begins):
            save_move = False
            can_monster_attack = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, save_mes_3)

            if dialogue_completed:
                save_action = 1
                save = True
                save_begins = False

            draw_text(typing_text, 50, WHITE, 160, 560)

        # Check for interaction with save zone 4 (home)
        if (is_in_interaction_range((player_map_x, player_map_y), (45980, -9500), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and save_action == 0):
            current_save = "Руины - Дом"
            save_begins = True
        if (is_in_interaction_range((player_map_x, player_map_y), (45980, -9500), interaction_range)
                and save_begins):
            save_move = False
            can_monster_attack = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, save_mes_4)

            if dialogue_completed:
                save_action = 1
                save = True
                save_begins = False

            draw_text(typing_text, 50, WHITE, 160, 560)

        fire_animation_data['timer'] += delta_time
        if fire_animation_data['timer'] >= fire_animation_data['speed']:
            fire_animation_data['timer'] = 0
            fire_animation_data['frame'] = (fire_animation_data['frame'] + 1) % 3

        current_fire_image = fire_frames[fire_animation_data['frame']]
        screen.blit(current_fire_image, (-camera_offset_x + 44203, -camera_offset_y - 11315))

        # Columns ruins 19-23
        screen.blit(column_down, (-camera_offset_x + 42035, -camera_offset_y - 5990))
        screen.blit(column_down, (-camera_offset_x + 42605, -camera_offset_y - 6190))
        screen.blit(column_down, (-camera_offset_x + 42575, -camera_offset_y - 5664))
        screen.blit(column_down, (-camera_offset_x + 46640, -camera_offset_y - 4919))
        screen.blit(column_down, (-camera_offset_x + 46870, -camera_offset_y - 4564))
        screen.blit(column_down, (-camera_offset_x + 46335, -camera_offset_y - 4274))
        screen.blit(column_down, (-camera_offset_x + 44020, -camera_offset_y - 4436))
        screen.blit(column_down, (-camera_offset_x + 44340, -camera_offset_y - 4636))
        screen.blit(column_down, (-camera_offset_x + 43805, -camera_offset_y - 4976))
        screen.blit(column_down, (-camera_offset_x + 44030, -camera_offset_y - 6404))
        screen.blit(column_down, (-camera_offset_x + 43860, -camera_offset_y - 6859))
        screen.blit(column_down, (-camera_offset_x + 44395, -camera_offset_y - 6999))

        # Spikes ruins 19-23
        screen.blit(opened_spike_19_23, (42500 - camera_offset_x, -5500 - camera_offset_y))
        screen.blit(opened_spike_19_23, (42565 - camera_offset_x, -5500 - camera_offset_y))
        if blue_switch:
            screen.blit(opened_spike_19_23, (46130 - camera_offset_x, -4445 - camera_offset_y))
            screen.blit(opened_spike_19_23, (46130 - camera_offset_x, -4380 - camera_offset_y))
        else:
            if -4720 < player_map_y < -4270:
                player_map_x = max(46190, player_map_x)

        if red_switch:
            screen.blit(opened_spike_19_23, (43870 - camera_offset_x, -5210 - camera_offset_y))
            screen.blit(opened_spike_19_23, (43935 - camera_offset_x, -5210 - camera_offset_y))
        else:
            if 43730 < player_map_x < 44150:
                player_map_y = max(player_map_y, -5200)

        if green_switch:
            screen.blit(opened_spike_19_23, (44630 - camera_offset_x, -6955 - camera_offset_y))
            screen.blit(opened_spike_19_23, (44630 - camera_offset_x, -6890 - camera_offset_y))
        else:
            if -7170 < player_map_y < -6715:
                player_map_x = min(44570, player_map_x)

        if not handholding_active and not ruffle_toriel:

            player_world_x = player_x + camera_offset_x
            player_world_y = player_y + camera_offset_y

            if MIRROR_X_MIN <= player_world_x <= MIRROR_X_MAX:
                mirror_image = player_animations[mirror_animation_data['direction']][mirror_animation_data['frame']]

                h = mirror_image.get_height()

                mirror_world_y = 2 * REFLECT_LINE_Y_WORLD - player_world_y - 2 * h

                mirror_y = mirror_world_y - camera_offset_y
                mirror_x = player_x

                screen.blit(mirror_image, (mirror_x, mirror_y))

            screen.blit(load_map("for_mirror"), (-camera_offset_x + 49645, -camera_offset_y - 11500))

            player_image = player_animations[animation_data['direction']][animation_data['frame']]
            screen.blit(player_image, (player_x, player_y))
        else:
            toriel_speed = 2

        screen.blit(column_up, (-camera_offset_x + 42035, -camera_offset_y - 6156))
        screen.blit(column_up, (-camera_offset_x + 42605, -camera_offset_y - 6356))
        screen.blit(column_up, (-camera_offset_x + 42575, -camera_offset_y - 5830))
        screen.blit(column_up, (-camera_offset_x + 46640, -camera_offset_y - 5085))
        screen.blit(column_up, (-camera_offset_x + 46870, -camera_offset_y - 4730))
        screen.blit(column_up, (-camera_offset_x + 46335, -camera_offset_y - 4440))
        screen.blit(column_up, (-camera_offset_x + 44020, -camera_offset_y - 4602))
        screen.blit(column_up, (-camera_offset_x + 44340, -camera_offset_y - 4802))
        screen.blit(column_up, (-camera_offset_x + 43805, -camera_offset_y - 5142))
        screen.blit(column_up, (-camera_offset_x + 44030, -camera_offset_y - 6570))
        screen.blit(column_up, (-camera_offset_x + 43860, -camera_offset_y - 7025))
        screen.blit(column_up, (-camera_offset_x + 44395, -camera_offset_y - 7165))

        screen.blit(tree_img, (-camera_offset_x + 46098, -camera_offset_y - 9098))

        # Info tables at colorful tumblers
        if (is_in_interaction_range((player_map_x, player_map_y), (41995, -6425), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
            info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (41995, -6425), interaction_range)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, info_table_11)

            if dialogue_completed:
                can_move = True
                info_state = False

            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (46295, -4715), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
            info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (46295, -4715), interaction_range)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, info_table_12)

            if dialogue_completed:
                can_move = True
                info_state = False

            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (44505, -4805), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
            info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (44505, -4805), interaction_range)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, info_table_13)

            if dialogue_completed:
                can_move = True
                info_state = False

            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (44135, -7155), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
            info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (44135, -7155), interaction_range)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, info_table_14)

            if dialogue_completed:
                can_move = True
                info_state = False

            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (46205, -8830), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
                    info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (46205, -8830), interaction_range)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, tree_msg)
        
            if dialogue_completed:
                can_move = True
                info_state = False
        
            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (44595, -11335), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
                    info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (44595, -11335), interaction_range)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, home_msg_1)
                
            if dialogue_completed:
                can_move = True
                info_state = False
                
            draw_text(typing_text, 50, WHITE, 160, 560)
        
        if (is_in_interaction_range((player_map_x, player_map_y), (44230, -11335), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state and toriel_current_point != 74):
                    info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (44230, -11335), interaction_range)
                and info_state and toriel_current_point != 74):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, home_msg_3)
                        
            if dialogue_completed:
                can_move = True
                info_state = False
                        
            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (44105, -11245), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state and toriel_current_point != 74):
                    info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (44105, -11245), interaction_range)
                and info_state and toriel_current_point != 74):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, home_msg_4)
                                
            if dialogue_completed:
                can_move = True
                info_state = False
                                
            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (43920, -12315), interaction_range-30)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
                    info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (43920, -12315), interaction_range-30)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, home_msg_5)
                                
            if dialogue_completed:
                can_move = True
                info_state = False
                                
            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (43810, -12315), interaction_range-30)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
                    info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (43810, -12315), interaction_range-30)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, home_msg_6)
                                
            if dialogue_completed:
                can_move = True
                info_state = False
                                
            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (44010, -12315), interaction_range-30)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
                    info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (44010, -12315), interaction_range-30)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, home_msg_7)
                                
            if dialogue_completed:
                can_move = True
                info_state = False
                                
            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (44105, -12315), interaction_range-30)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
                    info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (44105, -12315), interaction_range-30)
                and info_state and toriel_current_point != 74):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, home_msg_8)
                                
            if dialogue_completed:
                can_move = True
                info_state = False
                                
            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (44105, -12315), interaction_range-30)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state and is_pie):
                    info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (44105, -12315), interaction_range-30)
                and info_state and toriel_current_point == 74 and is_pie):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, ["* Вы нaшли кусок\n  ириско-коричного пирога."])
                                
            if dialogue_completed:
                can_move = True
                info_state = False
                add_item_to_inventory(inventory, "Ирисковый пирог", "food", player_hp, 1)
                is_pie = False
                                
            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (44205, -12315), interaction_range-30)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
                    info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (44205, -12315), interaction_range-30)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, home_msg_9)
                                
            if dialogue_completed:
                can_move = True
                info_state = False
                                
            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (48410, -11105), interaction_range-30)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
                    info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (48410, -11105), interaction_range-30)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            if not read:
                dialogue_completed = update_typing_text_with_delay(delta_time, home_msg_10)
            else:
                dialogue_completed = update_typing_text_with_delay(delta_time, home_msg_23)
                                
            if dialogue_completed:
                can_move = True
                info_state = False
                                
            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (48385, -12120), interaction_range-30)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
                    info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (48385, -12120), interaction_range-30)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, home_msg_11)
                                
            if dialogue_completed:
                can_move = True
                info_state = False
                                
            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (48100, -12255), interaction_range-30)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
                    info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (48100, -12255), interaction_range-30)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, home_msg_12)
                                
            if dialogue_completed:
                can_move = True
                info_state = False
                                
            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (47985, -12285), interaction_range-30)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
                    info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (47985, -12285), interaction_range-30)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, home_msg_13)
                                
            if dialogue_completed:
                can_move = True
                info_state = False
                                
            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (49495, -11990), interaction_range-30)
                and read_book):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, home_msg_15)
                                
            if dialogue_completed:
                can_move = True
                read_book = False
                                
            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (49495, -11990), interaction_range-30)
                and keys[pygame.K_z] and not info_state):
            info_state = True
        
        if (is_in_interaction_range((player_map_x, player_map_y), (49495, -11990), interaction_range-30)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            draw_text("* Это дневник Ториэль.\n* Прочесть обведенный отрывок?", 50, WHITE, 160, 560)
            draw_text("Да", 50, WHITE, 500, 680)
            draw_text("Нет", 50, WHITE, 840, 680)

            if read_toriel_book == 1:
                screen.blit(heart_image, (440, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            read_toriel_book += 1
                        elif event.key == pygame.K_RETURN:
                            info_state = False
                            read_book = True
            
            if read_toriel_book == 2:
                screen.blit(heart_image, (780, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_a:
                            read_toriel_book -= 1
                        elif event.key == pygame.K_RETURN:
                            read_toriel_book = 1
                            info_state = False
                            can_move = True
            

        if (is_in_interaction_range((player_map_x, player_map_y), (49495, -11910), interaction_range-30)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
                    info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (49495, -11910), interaction_range-30)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, home_msg_16)
                                
            if dialogue_completed:
                can_move = True
                info_state = False
                                
            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (49700, -12295), interaction_range-30)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
                    info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (49700, -12295), interaction_range-30)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, home_msg_17)
                                
            if dialogue_completed:
                can_move = True
                info_state = False
                read = True
                                
            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (49895, -12305), interaction_range-30)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
                    info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (49895, -12305), interaction_range-30)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, home_msg_18)
                                
            if dialogue_completed:
                can_move = True
                info_state = False
                                
            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (49565, -12210), interaction_range-30)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
                    info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (49565, -12210), interaction_range-30)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, home_msg_19)
                                
            if dialogue_completed:
                can_move = True
                info_state = False
                                
            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (49415, -11105), interaction_range-30)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
                    info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (49415, -11105), interaction_range-30)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, home_msg_20)
                                
            if dialogue_completed:
                can_move = True
                info_state = False
                                
            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (49530, -11135), interaction_range-30)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
                    info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (49530, -11135), interaction_range-30)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, home_msg_21)
                                
            if dialogue_completed:
                can_move = True
                info_state = False
                                
            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (49780, -11135), interaction_range-30)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
                    info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (49780, -11135), interaction_range-30)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, home_msg_22)
                                
            if dialogue_completed:
                can_move = True
                info_state = False
                                
            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (49935, -11105), interaction_range-30)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
                    info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (49935, -11105), interaction_range-30)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            if not read:
                dialogue_completed = update_typing_text_with_delay(delta_time, home_msg_10)
            else:
                dialogue_completed = update_typing_text_with_delay(delta_time, home_msg_23)
                                
            if dialogue_completed:
                can_move = True
                info_state = False
                                
            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (46515, -11355), interaction_range-30)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
                    info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (46515, -11355), interaction_range-30)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, home_msg_24)
                                
            if dialogue_completed:
                can_move = True
                info_state = False
                                
            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (45850, -11325), interaction_range-30)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
                    info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (45850, -11325), interaction_range-30)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, home_msg_25)
                                
            if dialogue_completed:
                can_move = True
                info_state = False
                                
            draw_text(typing_text, 50, WHITE, 160, 560)
        
        # Interaction with Toriel in chair
        if (is_in_interaction_range((player_map_x, player_map_y), (44180, -11290), interaction_range-30)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state and toriel_current_point == 74 and first_chair_dialogue):
                    info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (44180, -11290), interaction_range-30)
                and info_state and toriel_current_point == 74 and first_chair_dialogue):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, toriel_chair_mes_1)
                                
            if dialogue_completed:
                info_state = False
                first_chair_choice = True
                first_chair_dialogue = False
                                
            draw_text(typing_text, 50, WHITE, 160, 560)

        if first_chair_choice:
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            draw_text("* Возможно, тeбe стоит вздремнyть.", 50, WHITE, 160, 560)
            draw_text("Да", 50, WHITE, 500, 680)
            draw_text("Нет", 50, WHITE, 840, 680)

            if chair_choice_action == 1:
                screen.blit(heart_image, (440, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            chair_choice_action += 1
                        elif event.key == pygame.K_RETURN:
                            first_chair_choice = False
                            second_chair_dialogue = True

            if chair_choice_action == 2:
                screen.blit(heart_image, (780, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_a:
                            chair_choice_action -= 1
                        elif event.key == pygame.K_RETURN:
                            first_chair_choice = False
                            chair_choice_action = 1
                            third_chair_dialogue = True

        if (is_in_interaction_range((player_map_x, player_map_y), (44180, -11290), interaction_range-30)
                and second_chair_dialogue and toriel_current_point == 74):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, toriel_chair_mes_2)
                                
            if dialogue_completed:
                second_chair_dialogue = False
                fourth_chair_dialogue = True
                can_move = True
                                
            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (44180, -11290), interaction_range-30)
                and third_chair_dialogue and toriel_current_point == 74):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, toriel_chair_mes_3)
                                
            if dialogue_completed:
                third_chair_dialogue = False
                fourth_chair_dialogue = True
                can_move = True
                                
            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (44180, -11290), interaction_range-30)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state and toriel_current_point == 74 and fourth_chair_dialogue):
                    info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (44180, -11290), interaction_range-30)
                and info_state and toriel_current_point == 74 and fourth_chair_dialogue):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, toriel_chair_mes_3_1)
                                
            if dialogue_completed:
                info_state = False
                second_chair_choice = True
                fourth_chair_dialogue = False
                                
            draw_text(typing_text, 50, WHITE, 160, 560)

        if second_chair_choice:
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            draw_text("* Что такое?", 50, WHITE, 160, 560)
            draw_text("Ничего", 50, WHITE, 500, 680)
            draw_text("Когда можно\nпойти домой?", 50, WHITE, 840, 620)

            if chair_choice_action == 1:
                screen.blit(heart_image, (440, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            chair_choice_action += 1
                        elif event.key == pygame.K_RETURN:
                            second_chair_choice = False
                            fifth_chair_dialogue = True

            if chair_choice_action == 2:
                screen.blit(heart_image, (780, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_a:
                            chair_choice_action -= 1
                        elif event.key == pygame.K_RETURN:
                            second_chair_choice = False
                            chair_choice_action = 1
                            sixth_chair_dialogue = True

        if (is_in_interaction_range((player_map_x, player_map_y), (44180, -11290), interaction_range-30)
                and fifth_chair_dialogue and toriel_current_point == 74):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, toriel_chair_mes_4)
                                
            if dialogue_completed:
                fifth_chair_dialogue = False
                seventh_chair_dialogue = True
                can_move = True
                                
            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (44180, -11290), interaction_range-30)
                and sixth_chair_dialogue and toriel_current_point == 74):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, toriel_chair_mes_4_1)
                                
            if dialogue_completed:
                sixth_chair_dialogue = False
                seventh_chair_dialogue = True
                can_move = True
                                
            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (44180, -11290), interaction_range-30)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state and toriel_current_point == 74 and seventh_chair_dialogue):
                    info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (44180, -11290), interaction_range-30)
                and info_state and toriel_current_point == 74 and seventh_chair_dialogue):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, toriel_chair_mes_5)
                                
            if dialogue_completed:
                info_state = False
                third_chair_choice = True
                seventh_chair_dialogue = False
                                
            draw_text(typing_text, 50, WHITE, 160, 560)

        if third_chair_choice:
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            draw_text("* Как насчет одного?", 50, WHITE, 160, 560)
            draw_text("Конечно", 50, WHITE, 500, 680)
            draw_text("Как выйти\nиз РУИН?", 50, WHITE, 840, 620)

            if chair_choice_action == 1:
                screen.blit(heart_image, (440, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            chair_choice_action += 1
                        elif event.key == pygame.K_RETURN:
                            third_chair_choice = False
                            eighth_chair_dialogue = True

            if chair_choice_action == 2:
                screen.blit(heart_image, (780, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_a:
                            chair_choice_action -= 1
                        elif event.key == pygame.K_RETURN:
                            third_chair_choice = False
                            chair_choice_action = 1
                            end_chair_dialogue = True

        if (is_in_interaction_range((player_map_x, player_map_y), (44180, -11290), interaction_range-30)
                and eighth_chair_dialogue and toriel_current_point == 74):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, toriel_chair_mes_6)
                                
            if dialogue_completed:
                eighth_chair_dialogue = False
                fourth_chair_choice = True
                can_move = True
                                
            draw_text(typing_text, 50, WHITE, 160, 560)

        if fourth_chair_choice:
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            draw_text("* Интересно?", 50, WHITE, 160, 560)
            draw_text("Ага", 50, WHITE, 500, 680)
            draw_text("Как выйти\nиз РУИН?", 50, WHITE, 840, 620)

            if chair_choice_action == 1:
                screen.blit(heart_image, (440, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            chair_choice_action += 1
                        elif event.key == pygame.K_RETURN:
                            fourth_chair_choice = False
                            ninth_chair_dialogue = True

            if chair_choice_action == 2:
                screen.blit(heart_image, (780, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_a:
                            chair_choice_action -= 1
                        elif event.key == pygame.K_RETURN:
                            fourth_chair_choice = False
                            chair_choice_action = 1
                            end_chair_dialogue = True

        if (is_in_interaction_range((player_map_x, player_map_y), (44180, -11290), interaction_range-30)
                and ninth_chair_dialogue and toriel_current_point == 74):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, toriel_chair_mes_7)
                                
            if dialogue_completed:
                ninth_chair_dialogue = False
                fifth_chair_choice = True
                can_move = True
                                
            draw_text(typing_text, 50, WHITE, 160, 560)

        if fifth_chair_choice:
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            draw_text("* Что такoe?", 50, WHITE, 160, 560)
            draw_text("Ничего", 50, WHITE, 500, 680)
            draw_text("Как выйти\nиз РУИН?", 50, WHITE, 840, 620)

            if chair_choice_action == 1:
                screen.blit(heart_image, (440, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            chair_choice_action += 1
                        elif event.key == pygame.K_RETURN:
                            fifth_chair_choice = False
                            tenth_chair_dialogue = True

            if chair_choice_action == 2:
                screen.blit(heart_image, (780, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_a:
                            chair_choice_action -= 1
                        elif event.key == pygame.K_RETURN:
                            fifth_chair_choice = False
                            chair_choice_action = 1
                            end_chair_dialogue = True

        if (is_in_interaction_range((player_map_x, player_map_y), (44180, -11290), interaction_range-30)
                and tenth_chair_dialogue and toriel_current_point == 74):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, toriel_chair_mes_8)
                                
            if dialogue_completed:
                tenth_chair_dialogue = False
                fifth_chair_choice = True
                can_move = True
                                
            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (44180, -11290), interaction_range-30)
                and end_chair_dialogue and toriel_current_point == 74):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, toriel_chair_mes_9)
                                
            if dialogue_completed:
                end_chair_dialogue = False
                toriel_end = True
                can_move = True
                                
            draw_text(typing_text, 50, WHITE, 160, 560)

        # Ruins 19-23 (colorful tumblers)
        if ((is_in_interaction_range((player_map_x, player_map_y), (41915, -6050), interaction_range+20) or
             is_in_interaction_range((player_map_x, player_map_y), (42485, -6245), interaction_range+20) or
             is_in_interaction_range((player_map_x, player_map_y), (42700, -5765), interaction_range+60))
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not switch_state_before):
            switch_state_before = True
        if ((is_in_interaction_range((player_map_x, player_map_y), (41915, -6050), interaction_range+20) or
             is_in_interaction_range((player_map_x, player_map_y), (42485, -6245), interaction_range+20) or
             is_in_interaction_range((player_map_x, player_map_y), (42700, -5765), interaction_range+60)) and switch_state_before):
            can_move = False
            
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            draw_text("* Переключатель.\n* Нажать на него?", 50, WHITE, 160, 560)
            draw_text("Да", 50, WHITE, 500, 680)
            draw_text("Нет", 50, WHITE, 840, 680)

            if switch_choice_action == 1:
                screen.blit(heart_image, (440, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            switch_choice_action += 1
                        elif event.key == pygame.K_RETURN:
                            switch_state_after = True
                            typing_text = ""

            if switch_choice_action == 2:
                screen.blit(heart_image, (780, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_a:
                            switch_choice_action -= 1
                        elif event.key == pygame.K_RETURN:
                            switch_choice = True
                            typing_text = ""
        
        if switch_state_after:
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_without_delay(delta_time, ["* Ничего не произошло."])

            if dialogue_completed:
                switch_state_before = False
                switch_state_after = False

            draw_text(typing_text, 50, WHITE, 160, 560)

        if switch_choice:
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_without_delay(delta_time, [""])

            if dialogue_completed:
                switch_state_before = False
                switch_choice = False

            draw_text(typing_text, 50, WHITE, 160, 560)

        if (is_in_interaction_range((player_map_x, player_map_y), (46705, -5020), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not switch_state_before):
            switch_state_before = True
        if (is_in_interaction_range((player_map_x, player_map_y), (46705, -5020), interaction_range+20)
              and switch_state_before):
            can_move = False
            
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            draw_text("* Переключатель.\n* Нажать на него?", 50, WHITE, 160, 560)
            draw_text("Да", 50, WHITE, 500, 680)
            draw_text("Нет", 50, WHITE, 840, 680)

            if switch_choice_action == 1:
                screen.blit(heart_image, (440, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            switch_choice_action += 1
                        elif event.key == pygame.K_RETURN:
                            switch_state_true = True
                            typing_text = ""

            if switch_choice_action == 2:
                screen.blit(heart_image, (780, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_a:
                            switch_choice_action -= 1
                        elif event.key == pygame.K_RETURN:
                            switch_choice = True
                            typing_text = ""

        if (is_in_interaction_range((player_map_x, player_map_y), (43765, -4970), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not switch_state_before):
            switch_state_before = True
        if (is_in_interaction_range((player_map_x, player_map_y), (43765, -4970), interaction_range+20)
              and switch_state_before):
            can_move = False
            
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            draw_text("* Переключатель.\n* Нажать на него?", 50, WHITE, 160, 560)
            draw_text("Да", 50, WHITE, 500, 680)
            draw_text("Нет", 50, WHITE, 840, 680)

            if switch_choice_action == 1:
                screen.blit(heart_image, (440, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            switch_choice_action += 1
                        elif event.key == pygame.K_RETURN:
                            switch_state_true = True
                            typing_text = ""

            if switch_choice_action == 2:
                screen.blit(heart_image, (780, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_a:
                            switch_choice_action -= 1
                        elif event.key == pygame.K_RETURN:
                            switch_choice = True
                            typing_text = ""

        if (is_in_interaction_range((player_map_x, player_map_y), (43915, -6960), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not switch_state_before):
            switch_state_before = True
        if (is_in_interaction_range((player_map_x, player_map_y), (43915, -6960), interaction_range+20)
              and switch_state_before):
            can_move = False
            
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            draw_text("* Переключатель.\n* Нажать на него?", 50, WHITE, 160, 560)
            draw_text("Да", 50, WHITE, 500, 680)
            draw_text("Нет", 50, WHITE, 840, 680)

            if switch_choice_action == 1:
                screen.blit(heart_image, (440, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            switch_choice_action += 1
                        elif event.key == pygame.K_RETURN:
                            switch_state_true = True
                            typing_text = ""

            if switch_choice_action == 2:
                screen.blit(heart_image, (780, 695))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_a:
                            switch_choice_action -= 1
                        elif event.key == pygame.K_RETURN:
                            switch_choice = True
                            typing_text = ""

        if switch_state_true:
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_without_delay(delta_time, ["* Вы слышите звук щелчка."])

            if dialogue_completed:
                if is_in_interaction_range((player_map_x, player_map_y), (46705, -5020), interaction_range+20):
                    blue_switch = True
                if is_in_interaction_range((player_map_x, player_map_y), (43915, -6960), interaction_range+20):
                    green_switch = True
                if is_in_interaction_range((player_map_x, player_map_y), (43765, -4970), interaction_range+60):
                    red_switch = True
                switch_state_before = False
                switch_state_true = False

            draw_text(typing_text, 50, WHITE, 160, 560)
        
        if (teleports["at_blue_switch_1"].colliderect(future_rect)
        or teleports["at_blue_switch_2"].colliderect(future_rect)
        or teleports["at_red_switch_1"].colliderect(future_rect)
        or teleports["at_red_switch_2"].colliderect(future_rect)
        or teleports["at_green_switch_1"].colliderect(future_rect)
        or teleports["at_green_switch_2"].colliderect(future_rect)):
            if is_heap_visible:
                is_heap_visible = False
            if not is_heap_visible:
                is_heap_visible = True
                heap_map_x = player_map_x
                heap_map_y = player_map_y + 70
            standard = False
            is_teleporting = True
            teleport_start_time = time.time()
            player_tp_x, player_tp_y = 45590, -5880

        if is_heap_visible:
            screen.blit(heap_new, (heap_map_x - camera_offset_x, heap_map_y - camera_offset_y))

        # Info Froggit near the knife        
        if (is_in_interaction_range((player_map_x, player_map_y), (47910, -7060), interaction_range)
                and (keys[pygame.K_RETURN] or keys[pygame.K_z]) and not info_state):
            info_state = True
        if (is_in_interaction_range((player_map_x, player_map_y), (47910, -7060), interaction_range)
                and info_state):
            can_move = False
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, info_froggit_knife)

            if dialogue_completed:
                can_move = True
                info_state = False

            draw_text(typing_text, 50, WHITE, 160, 560)

        # Night
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_RETURN, pygame.K_z):
                    if is_in_interaction_range((player_map_x, player_map_y), (47895, -12255), interaction_range):
                        is_night = not is_night

        if is_night:
            screen.blit(blanket, (blanket_map_x - camera_offset_x, blanket_map_y - camera_offset_y))

        if (48240 <= player_map_x <= 48250) and (-12200 <= player_map_y <= -12150) and is_night and not is_aweking and not is_sleep:
            is_sleep = True

        if is_sleep:
            can_move = False
            if player_map_x < 48325:
                player_map_x += 1
            if player_map_y > -12210:
                player_map_y -= 1

            if player_map_x >= 48325 and player_map_y <= -12210:
                animation_data['direction'] = 'down'
                alpha_ratio = min(alpha_ratio + 2.5, 255)
                black_screen.set_alpha(int(alpha_ratio))
                screen.blit(black_screen, (0, 0))
                if alpha_ratio >= 255:
                    is_sleep = False
                    is_aweking = True
                    pie_visible = True

        if is_aweking:
            can_move = False
            alpha_ratio = max(alpha_ratio - 2.5, 0)
            black_screen.set_alpha(int(alpha_ratio))
            screen.blit(black_screen, (0, 0))
            if alpha_ratio <= 0:
                animation_data['direction'] = 'left'
                if player_map_x > 48235:
                    player_map_x -= 1
                if player_map_y < -12175:
                    player_map_y += 1
                if player_map_x <= 48235 and player_map_y >= -12175:
                    is_aweking = False
                    can_move = True

        # Flowey End
        if not flowey_end_end:
            screen.blit(load_enemies("flowey_end_img"), (51750 - camera_offset_x, -16280 - camera_offset_y))

        if player_map_y <= -16060 and not flowey_end_end:
            can_move = False
            fade_to_music("flowey", 1000)
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
            screen.blit(load_enemies("kind_flowey"), (150, 580))
            delta_time = clock.tick(60) / 1000.0
            if ruins_genocide_counter == 22:
                dialogue_completed = update_typing_text_with_delay(delta_time, end_flowey_genocide_mes)
            elif 0 < ruins_genocide_counter < 22:
                dialogue_completed = update_typing_text_with_delay(delta_time, end_flowey_mes_with_exp)
            elif ruins_genocide_counter == 0:
                dialogue_completed = update_typing_text_with_delay(delta_time, end_flowey_mes_without_exp)

            if dialogue_completed:
                flowey_end_end = True
                start_laugh = time.time()
                idx = 0
                last_switch = start_laugh

            draw_text(typing_text, 50, WHITE, 340, 560)

        if flowey_end_end and not end_flowey_laugh:
            can_move = False
            fade_to_music("flowey_laugh", 1)
            now = time.time()

            if now - last_switch >= 1.0 / 20:
                idx = (idx + 1) % len(flowey_end_names)
                last_switch = now

            screen.blit(load_enemies(flowey_end_names[idx]), (51753 - camera_offset_x, -16320 - camera_offset_y))

            if now - start_laugh >= 5:
                fade_to_music("ruins", 1000)
                end_flowey_laugh = True

        # The End
        if player_map_x == 100000 and player_map_y == 100000:
            can_move = False
            now = time.time()

            if now - end_time <= 10:
                screen.blit(screen_undertale, (0, 0))
            else:
                screen.blit(screen_by_maxsolotlik, (0, 0))
            
    # Teleporting action
    if is_teleporting:
        player_map_x, player_map_y = player_tp_x, player_tp_y
        alpha_ratio = min(alpha_ratio + 1.5, 255)
        black_screen.set_alpha(int(alpha_ratio))
        screen.blit(black_screen, (0, 0))
        if alpha_ratio >= 255:
            is_teleporting = False
            standard = True
            alpha_ratio = 0
            if player_tp_x == 3035 and player_tp_y == -1710:
                fade_to_music("ruins", 1000)

            if player_tp_x == 100000 and player_tp_y == 100000:
                fade_to_music("silence", 1000)
                end_time = time.time()

    # Save the game action
    if save:
        if not saved:
            pygame.draw.rect(screen, BLACK, (440, 240, 650, 300), 0)
            pygame.draw.rect(screen, WHITE, (440, 240, 650, 300), 10)
            draw_text(f"{name}", 42, WHITE, 480, 270)
            draw_text(f"УР {current_lvl}", 42, WHITE, 935, 270)
            draw_text(f"{previous_save}", 42, WHITE, 485, 340)
            draw_text("Сохранить", 42, WHITE, 520, 450)
            draw_text("Вернуться", 42, WHITE, 820, 450)

            current_hp = player_hp

            if save_action == 1:
                screen.blit(heart_image, (480, 460))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            save_action = 2
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            previous_save = current_save
                            saved = True
                            session_time = int(time.time() - session_start)
                            total_playtime = playtime + session_time
                            save_game(player_map_x, player_map_y, score, mercy, current_track, current_lvl,
                                      current_save, money, player_counter, candies_taken, ruins_genocide_counter,
                                      ruins_pacifist_counter, yellow_text, pink_text, current_armor, current_weapon, total_playtime)
                            save_toriel_state()
                            save_inventory(inventory)
                            playtime = total_playtime
                            session_start = time.time()

            if save_action == 2:
                screen.blit(heart_image, (780, 460))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_a:
                            save_action = 1
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            completely_saved = True

                if completely_saved:
                    delta_time = clock.tick(60) / 50.0
                    delay = update_typing_text_without_delay(delta_time, " ")

                    if delay:
                        completely_saved = False
                        current_save = previous_save
                        save = False
                        save_move = True
                        can_monster_attack = True
                        save_action = 0

        if saved:
            pygame.draw.rect(screen, BLACK, (440, 240, 650, 300), 0)
            pygame.draw.rect(screen, WHITE, (440, 240, 650, 300), 10)
            draw_text(f"{name}", 42, GOLD, 480, 270)
            draw_text(f"УР {current_lvl}", 42, GOLD, 935, 270)
            draw_text(f"{current_save}", 42, GOLD, 485, 340)
            draw_text("Файл сохранен.", 42, GOLD, 520, 450)
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN or event.key == pygame.K_z:
                        completely_saved = True

            if completely_saved:
                delta_time = clock.tick(60) / 50.0
                delay = update_typing_text_without_delay(delta_time, " ")

                if delay:
                    completely_saved = False
                    save_action = 0
                    save = False
                    save_move = True
                    can_monster_attack = True
                    saved = False

    # Candies
    if candies:
        pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
        pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)
        draw_text("* Там написано 'Возьмите одну'.", 50, WHITE, 160, 560)
        draw_text("* Взять конфету?", 50, WHITE, 160, 620)
        draw_text("Да", 50, WHITE, 460, 690)
        draw_text("Нет", 50, WHITE, 810, 690)

        if candies_action == 1:
            screen.blit(heart_image, (410, 705))
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_d:
                        candies_action = 2
                    elif event.key == pygame.K_RETURN:
                        candies_taken += 1
                        add_item_to_inventory(inventory, "Монстроконфета", "food", 10, 1)
                        is_taken = True
                    elif event.key == pygame.K_BACKSPACE:
                        candies = False

        if candies_action == 2:
            screen.blit(heart_image, (760, 705))
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_a:
                        candies_action = 1
                    elif event.key == pygame.K_RETURN:
                        not_taken = True
                    elif event.key == pygame.K_BACKSPACE:
                        candies = False

        if is_taken:
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)

            if candies_taken == 1:
                dialogue_completed = update_typing_text_with_delay(delta_time, candies_mes_2)
            elif candies_taken == 2:
                dialogue_completed = update_typing_text_with_delay(delta_time, candies_mes_4)
            elif candies_taken == 3:
                dialogue_completed = update_typing_text_with_delay(delta_time, candies_mes_5)
            elif candies_taken == 4:
                dialogue_completed = update_typing_text_with_delay(delta_time, candies_mes_6)

            if dialogue_completed:
                candies = False
                save_move = True
                take_candies = False
                is_taken = False
                candies_action = 0

            draw_text(typing_text, 50, WHITE, 160, 560)

        if not_taken:
            pygame.draw.rect(screen, BLACK, (100, 530, 1300, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 530, 1300, 250), 10)

            dialogue_completed = update_typing_text_with_delay(delta_time, candies_mes_3)

            if dialogue_completed:
                candies = False
                save_move = True
                take_candies = False
                not_taken = False
                candies_action = 0

            draw_text(typing_text, 50, WHITE, 160, 560)

    # Phone action
    if phone:
        if phone_menu:
            pygame.draw.rect(screen, BLACK, (100, 100, 320, 300), 0)
            pygame.draw.rect(screen, WHITE, (100, 100, 320, 300), 10)
            pygame.draw.rect(screen, BLACK, (100, 410, 320, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 410, 320, 250), 10)
            draw_text(f"{name}", 42, WHITE, 140, 130)
            draw_text(f"УР {current_lvl}", 42, WHITE, 140, 190)
            draw_text(f"HP {player_hp}", 42, WHITE, 140, 250)
            draw_text(f"$ {money}", 42, WHITE, 140, 310)
            draw_text("ВЕЩИ", 42, WHITE, 230, 440)
            draw_text("СТАТ", 42, WHITE, 230, 500)
            draw_text("ТЕЛ", 42, WHITE, 230, 560)

            if phone_action == 1:
                screen.blit(heart_image, (160, 450))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_s:
                            phone_action += 1
                        elif event.key == pygame.K_RETURN:
                            phone_menu = False
                            things_menu = True
                            phone_action = 1
                        elif event.key == pygame.K_BACKSPACE:
                            phone = False
                            phone_move = True
                            can_monster_attack = True

            if phone_action == 2:
                screen.blit(heart_image, (160, 510))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_s:
                            phone_action += 1
                        elif event.key == pygame.K_w:
                            phone_action -= 1
                        elif event.key == pygame.K_RETURN:
                            phone_menu = False
                            statistics_menu = True
                            menu_action = 1
                        elif event.key == pygame.K_BACKSPACE:
                            phone = False
                            phone_move = True
                            can_monster_attack = True

            if phone_action == 3:
                screen.blit(heart_image, (160, 570))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_w:
                            phone_action -= 1
                        elif event.key == pygame.K_RETURN:
                            phone_menu = False
                            call_menu = True
                            phone_action = 1
                        elif event.key == pygame.K_BACKSPACE:
                            phone = False
                            phone_move = True
                            can_monster_attack = True

        if things_menu:
            # Отрисовка меню инвентаря
            draw_inventory_menu(screen, inventory)

            # Обработка ввода
            handle_inventory_input(inventory)

        if show_dialogue:
            pygame.draw.rect(screen, BLACK, (100, 670, 1300, 190), 0)
            pygame.draw.rect(screen, WHITE, (100, 670, 1300, 190), 10)

            delta_time = clock.tick(60) / 1000.0

            # Используем нашу собственную функцию для инвентарных диалогов
            if not inventory_dialogue_completed:
                inventory_dialogue_completed = update_inventory_dialogue(delta_time)
            else:
                things_menu = False
                phone = False
                show_dialogue = False
                phone_move = True
                can_monster_attack = True
                phone_menu = True
                typing_text = ""
                reset_inventory_state()

            # Отображаем текущий текст диалога
            draw_text(inventory_typing_text, 46, WHITE, 340, 700)

        if statistics_menu:
            pygame.draw.rect(screen, BLACK, (100, 100, 320, 300), 0)
            pygame.draw.rect(screen, WHITE, (100, 100, 320, 300), 10)
            pygame.draw.rect(screen, BLACK, (100, 410, 320, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 410, 320, 250), 10)
            draw_text(f"{name}", 42, WHITE, 140, 130)
            draw_text(f"УР {current_lvl}", 42, WHITE, 140, 190)
            draw_text(f"HP {player_hp}", 42, WHITE, 140, 250)
            draw_text(f"$ {money}", 42, WHITE, 140, 310)
            draw_text("ВЕЩИ", 42, WHITE, 230, 440)
            draw_text("СТАТ", 42, WHITE, 230, 500)
            draw_text("ТЕЛ", 42, WHITE, 230, 560)

            pygame.draw.rect(screen, BLACK, (450, 100, 750, 650), 0)
            pygame.draw.rect(screen, WHITE, (450, 100, 750, 650), 10)
            draw_text(f"{name}", 42, WHITE, 510, 140)
            draw_text(f"УР {current_lvl}", 42, WHITE, 510, 220)
            draw_text(f"HP {current_hp} / {player_hp}", 42, WHITE, 510, 280)
            draw_text(f"АТК {player_atk} ({current_weapon})", 42, WHITE, 510, 360)
            draw_text(f"ЗЩТ {player_def} ({current_armor})", 42, WHITE, 510, 420)
            draw_text(f"ОП: {exp}", 42, WHITE, 850, 360)
            draw_text(f"ДО УР: {exp_to_next_level(exp)}", 42, WHITE, 850, 420)
            draw_text(f"ОРУЖИЕ: {get_weapon_name(current_weapon)}", 42, WHITE, 510, 500)
            draw_text(f"БРОНЯ: {get_armor_name(current_armor)}", 42, WHITE, 510, 560)
            draw_text(f"МОНЕТЫ: {money}", 42, WHITE, 510, 640)

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_BACKSPACE:
                        statistics_menu = False
                        phone_menu = True
                        can_monster_attack = True

        if call_menu:
            pygame.draw.rect(screen, BLACK, (100, 100, 320, 300), 0)
            pygame.draw.rect(screen, WHITE, (100, 100, 320, 300), 10)
            pygame.draw.rect(screen, BLACK, (100, 410, 320, 250), 0)
            pygame.draw.rect(screen, WHITE, (100, 410, 320, 250), 10)
            draw_text(f"{name}", 42, WHITE, 140, 130)
            draw_text(f"УР {current_lvl}", 42, WHITE, 140, 190)
            draw_text(f"HP {player_hp}", 42, WHITE, 140, 250)
            draw_text(f"$ {money}", 42, WHITE, 140, 310)
            draw_text("ВЕЩИ", 42, WHITE, 230, 440)
            draw_text("СТАТ", 42, WHITE, 230, 500)
            draw_text("ТЕЛ", 42, WHITE, 230, 560)

            pygame.draw.rect(screen, BLACK, (450, 100, 750, 560), 0)
            pygame.draw.rect(screen, WHITE, (450, 100, 750, 560), 10)

            draw_text("Сказать \"Привет!\"", 42, WHITE, 550, 130)
            draw_text("Назвать её \"Мамой\"", 42, WHITE, 550, 190)
            draw_text("Флиртовать", 42, WHITE, 550, 250)

            if call_menu_action == 1:
                screen.blit(heart_image, (490, 139))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_s:
                            call_menu_action += 1
                        elif event.key == pygame.K_RETURN:
                            is_calling = True
                        elif event.key == pygame.K_BACKSPACE:
                            call_menu = False
                            phone_menu = True

                if is_calling:
                    pygame.draw.rect(screen, BLACK, (100, 670, 1300, 190), 0)
                    pygame.draw.rect(screen, WHITE, (100, 670, 1300, 190), 10)
                    screen.blit(load_enemies("toriel_talking_box"), (130, 700))
                    delta_time = clock.tick(60) / 1000.0
                    if toriel_hi_counter == 1:
                        dialogue_completed = update_typing_text_with_delay(delta_time, toriel_mes_16)
                    if toriel_hi_counter == 2:
                        dialogue_completed = update_typing_text_with_delay(delta_time, toriel_mes_17)
                    if toriel_hi_counter == 3:
                        dialogue_completed = update_typing_text_with_delay(delta_time, toriel_mes_18)
                    if toriel_hi_counter >= 4:
                        dialogue_completed = update_typing_text_with_delay(delta_time, toriel_mes_19)

                    if dialogue_completed:
                        call_menu = False
                        phone = False
                        toriel_hi_counter += 1
                        is_calling = False
                        phone_move = True
                        can_monster_attack = True
                        phone_menu = True

                    draw_text(typing_text, 40, WHITE, 340, 700)

            if call_menu_action == 2:
                screen.blit(heart_image, (490, 199))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_s:
                            call_menu_action += 1
                        if event.key == pygame.K_w:
                            call_menu_action -= 1
                        elif event.key == pygame.K_RETURN:
                            is_calling = True
                        elif event.key == pygame.K_BACKSPACE:
                            call_menu = False
                            phone_menu = True

                if is_calling:
                    pygame.draw.rect(screen, BLACK, (100, 670, 1300, 190), 0)
                    pygame.draw.rect(screen, WHITE, (100, 670, 1300, 190), 10)
                    screen.blit(load_enemies("toriel_talking_box"), (130, 700))
                    delta_time = clock.tick(60) / 1000.0
                    dialogue_completed = update_typing_text_with_delay(delta_time, toriel_mes_20)

                    if dialogue_completed:
                        call_menu = False
                        phone = False
                        toriel_mama_counter += 1
                        is_calling = False
                        phone_move = True
                        phone_menu = True
                        call_menu_action = 1

                    draw_text(typing_text, 40, WHITE, 340, 700)

            if call_menu_action == 3:
                screen.blit(heart_image, (490, 259))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_w:
                            call_menu_action -= 1
                        elif event.key == pygame.K_RETURN:
                            is_calling = True
                        elif event.key == pygame.K_BACKSPACE:
                            call_menu = False
                            phone_menu = True

                if is_calling:
                    pygame.draw.rect(screen, BLACK, (100, 670, 1300, 190), 0)
                    pygame.draw.rect(screen, WHITE, (100, 670, 1300, 190), 10)
                    screen.blit(load_enemies("toriel_talking_box"), (130, 700))
                    delta_time = clock.tick(60) / 1000.0
                    if toriel_mama_counter == 1:
                        dialogue_completed = update_typing_text_with_delay(delta_time, toriel_mes_21)
                    else:
                        dialogue_completed = update_typing_text_with_delay(delta_time, toriel_mes_22)

                    if dialogue_completed:
                        call_menu = False
                        phone = False
                        toriel_flirt_counter += 1
                        is_calling = False
                        phone_move = True
                        phone_menu = True
                        call_menu_action = 1

                    draw_text(typing_text, 40, WHITE, 340, 700)

    # Battle with Flowey
    if battle_with_flowey:
        # Быстрая обработка событий
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Draw battlefield
        screen.fill(BLACK)
        pygame.draw.rect(screen, WHITE, (580, 460, 380, 250), 8)
        draw_text("HP", 42, WHITE, 660, 725)
        draw_text(f"{current_lvl}", 42, WHITE, 520, 725)
        draw_life_bar(screen, 750, 730, 60, 40, current_hp, player_hp)
        if current_hp >= 10:
            draw_text(f"{current_hp} / {player_hp}", 42, WHITE, 860, 725)
        if current_hp < 10:
            draw_text(f"0{current_hp} / {player_hp}", 42, WHITE, 860, 725)

        # Move the soul
        if keys[pygame.K_a] and heart_pos[0] > 590:
            heart_pos[0] -= heart_speed
        if keys[pygame.K_d] and heart_pos[0] < 920:
            heart_pos[0] += heart_speed
        if keys[pygame.K_w] and heart_pos[1] > 470:
            heart_pos[1] -= heart_speed
        if keys[pygame.K_s] and heart_pos[1] < 670:
            heart_pos[1] += heart_speed

        # Draw the soul
        screen.blit(heart_image, heart_pos)

        # 1st phase
        if battle_phase == 1 and wave_active:
            delta_time = clock.tick(60) / 1000.0
            if phase_counter == 1:
                screen.blit(load_enemies("kind_flowey"), (flowey_pos_x, flowey_pos_y))
                dialogue_completed = update_typing_text_without_delay(delta_time, flowey_mes_2)
            elif phase_counter == 2:
                screen.blit(load_enemies("cool_flowey"), (flowey_pos_x, flowey_pos_y))
                dialogue_completed = update_typing_text_without_delay(delta_time, flowey_mes_4)
            else:
                screen.blit(load_enemies("uhm_flowey"), (flowey_pos_x, flowey_pos_y))
                dialogue_completed = update_typing_text_without_delay(delta_time, flowey_mes_5)
            screen.blit(dialogue_cloud, (870, 250))
            if dialogue_completed:
                obstacles.clear()
                center_x, center_y = SCREEN_WIDTH // 2, SCREEN_HEIGHT + 100
                for i in range(5):
                    x = 400 + i * 180
                    y = 100
                    obstacles.append({
                        "x": x,
                        "y": y,
                        "target_x": center_x,
                        "target_y": center_y,
                        "speed": 0.01 * phase_counter,
                        "state": 0,
                        "last_toggle": pygame.time.get_ticks()
                    })
                wave_active = False

            draw_text(typing_text, 26, BLACK, 930, 265)

        if battle_phase == 1 and not wave_active:
            screen.blit(load_enemies("kind_flowey"), (flowey_pos_x, flowey_pos_y))
            all_collide = False
            for obs in obstacles[:]:
                dx = obs["target_x"] - obs["x"]
                dy = obs["target_y"] - obs["y"]
                obs["speed"] += 0.01
                dist = math.hypot(dx, dy)
                if dist > 0:
                    obs["x"] += (dx / dist) * obs["speed"]
                    obs["y"] += (dy / dist) * obs["speed"]

                current_time = pygame.time.get_ticks()
                if current_time - obs["last_toggle"] > 50:
                    obs["state"] = 1 - obs["state"]
                    obs["last_toggle"] = current_time

                if obs["state"] == 0:
                    image_to_draw = flowey_bullet
                else:
                    image_to_draw = flowey_bullet_rotate

                heart_rect = pygame.Rect(heart_pos[0], heart_pos[1], heart_image.get_width(),
                                         heart_image.get_height())

                rect = image_to_draw.get_rect(center=(obs["x"], obs["y"]))
                screen.blit(image_to_draw, rect.topleft)

                if rect.colliderect(heart_rect):
                    current_hp = 1
                    all_collide = True

                if dist < 5:
                    obstacles.clear()
                    phase_counter += 1
                    wave_active = True
                    if phase_counter == 4:
                        all_collide = True

            if all_collide:
                obstacles.clear()
                wave_start_time = pygame.time.get_ticks()

            if len(obstacles) == 0 and wave_start_time != 0:
                battle_phase = 2
                all_collide = False
                wave_active = True

        # 2nd phase
        if battle_phase == 2 and wave_active:
            screen.blit(load_enemies("evil_flowey"), (flowey_pos_x, flowey_pos_y))
            fade_to_music("silence", 1)
            delta_time = clock.tick(60) / 1000.0
            if phase_counter == 4:
                dialogue_completed = update_typing_text_without_delay(delta_time, flowey_mes_6)
            else:
                dialogue_completed = update_typing_text_without_delay(delta_time, flowey_mes_3)
            screen.blit(dialogue_cloud, (870, 250))
            if dialogue_completed:
                obstacles.clear()
                center_x, center_y = SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 150
                radius = 300
                num_obstacles = 60
                for i in range(num_obstacles):
                    angle = 2 * math.pi * i / num_obstacles
                    x = center_x + radius * math.cos(angle)
                    y = center_y + radius * math.sin(angle)
                    obstacles.append({
                        "x": x,
                        "y": y,
                        "target_x": center_x,
                        "target_y": center_y,
                        "speed": 0.4,
                        "state": 0,
                        "last_toggle": pygame.time.get_ticks()
                    })
                wave_active = False

            draw_text(typing_text, 26, BLACK, 930, 265)

        if battle_phase == 2 and not wave_active:
            screen.blit(load_enemies("mad_flowey"), (flowey_pos_x, flowey_pos_y))
            fade_to_music("flowey_laugh", 1)
            r_min = 80
            for obs in obstacles[:]:
                dx = obs["target_x"] - obs["x"]
                dy = obs["target_y"] - obs["y"]
                dist = math.hypot(dx, dy)
                if dist > r_min:
                    obs["x"] += (dx / dist) * obs["speed"]
                    obs["y"] += (dy / dist) * obs["speed"]
                else:
                    obstacles.clear()

                current_time = pygame.time.get_ticks()
                if current_time - obs["last_toggle"] > 50:
                    obs["state"] = 1 - obs["state"]
                    obs["last_toggle"] = current_time

                if obs["state"] == 0:
                    image_to_draw = flowey_bullet
                else:
                    image_to_draw = flowey_bullet_rotate

                heart_rect = pygame.Rect(heart_pos[0], heart_pos[1], heart_image.get_width(),
                                         heart_image.get_height())

                rect = image_to_draw.get_rect(center=(obs["x"], obs["y"]))
                screen.blit(image_to_draw, rect.topleft)

                if rect.colliderect(heart_rect):
                    current_hp = 1
                    obstacles.clear()

            if len(obstacles) == 0:
                if flowey_end is None:
                    fade_to_music("silence", 1)
                    current_hp = 20
                    flowey_end = time.time()
                    battle_phase = 0

        if flowey_end is not None:
            current_time = time.time()
            if current_time - flowey_end <= 1.0:
                screen.blit(load_enemies("omg_flowey"), (flowey_pos_x, flowey_pos_y))
            elif 1.0 < current_time - flowey_end <= 3.0:
                screen.blit(load_enemies("omg_flowey"), (flowey_pos_x, flowey_pos_y))
                if int((current_time - flowey_end - 1.0) * 10) % 2 == 0:
                    screen.blit(toriel_fire, (toriel_fire_x, toriel_fire_y))
            elif 3.0 < current_time - flowey_end <= 3.7:
                screen.blit(load_enemies("omg_flowey"), (flowey_pos_x, flowey_pos_y))
                screen.blit(toriel_fire, (toriel_fire_x, toriel_fire_y))
                if toriel_fire_x >= flowey_pos_x + 74:
                    toriel_fire_x -= 10
            elif 3.7 < current_time - flowey_end <= 5.5:
                screen.blit(load_enemies("died_flowey"), (flowey_pos_x, flowey_pos_y))
                if flowey_pos_x > -150:
                    flowey_pos_x -= 20
                    flowey_pos_y -= 5
            elif current_time - flowey_end > 5.5:
                screen.blit(toriel_soul, (toriel_battle_pos_x, toriel_battle_pos_y))
                if toriel_battle_pos_x >= 656:
                    toriel_battle_pos_x -= 6
                else:
                    fade_to_music("fallen_down", 1)
                    screen.blit(dialogue_cloud, (880, 90))
                    delta_time = clock.tick(60) / 1000.0
                    dialogue_completed = update_typing_text_with_delay(delta_time, toriel_mes_1)
                    if dialogue_completed:
                        battle_with_flowey = False
                        standard = True
                        score += 1
                        player_counter += 1

                    draw_text(typing_text, 26, BLACK, 940, 105)

    # Battle with Dummy
    if dummy:
        # Быстрая обработка событий
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        fade_to_music("anticipation", 1000)
        screen.fill(BLACK)
        pygame.draw.rect(screen, WHITE, (60, 450, 1440, 255), 10)
        pygame.draw.rect(screen, DARK_GREEN, (20, 20, 1500, 420), 2)
        pygame.draw.rect(screen, DARK_GREEN, (270, 20, 250, 420), 2)
        pygame.draw.rect(screen, DARK_GREEN, (520, 20, 250, 420), 2)
        pygame.draw.rect(screen, DARK_GREEN, (1020, 20, 250, 420), 2)
        pygame.draw.rect(screen, DARK_GREEN, (20, 230, 1500, 210), 2)
        draw_text(name, 35, WHITE, 50, 710)
        draw_text(f"lvl {current_lvl}", 35, WHITE, 330, 710)
        draw_text("HP", 35, WHITE, 600, 710)
        draw_life_bar(screen, 660, 715, 50, 30, current_hp, player_hp)
        if current_hp >= 10:
            draw_text(f"{current_hp} / {player_hp}", 35, WHITE, 735, 710)
        if current_hp < 10:
            draw_text(f"0{current_hp} / {player_hp}", 35, WHITE, 735, 710)

        # Main menu with dummy
        if menu:
            draw_text("* Вы столкнулись с Манекеном.", 50, WHITE, 120, 475)
            screen.blit(load_enemies("dummy_battle"), (580, 250))

            if action == 1:
                pygame.draw.rect(screen, YELLOW, (60, 760, 250, 80), 6)
                pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
                pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
                pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
                draw_text("БИТВА", 56, YELLOW, 130, 768)
                draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
                draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
                draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
                screen.blit(heart_image, (83, 786))

                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            action = min(action + 1, 4)
                        elif event.key == pygame.K_a:
                            action = max(action - 1, 1)
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            menu = False
                            battle_with_dummy = True

            if action == 2:
                pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
                pygame.draw.rect(screen, YELLOW, (445, 760, 280, 80), 6)
                pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
                pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
                draw_text("БИТВА", 56, ORANGE, 130, 768)
                draw_text("ДЕЙСТВ", 56, YELLOW, 515, 768)
                draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
                draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
                screen.blit(heart_image, (468, 786))

                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            action = min(action + 1, 4)
                        elif event.key == pygame.K_a:
                            action = max(action - 1, 1)
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            menu = False
                            dummy_action_1 = True

            if action == 3:
                pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
                pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
                pygame.draw.rect(screen, YELLOW, (860, 760, 220, 80), 6)
                pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
                draw_text("БИТВА", 56, ORANGE, 130, 768)
                draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
                draw_text("ВЕЩИ", 56, YELLOW, 930, 768)
                draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
                screen.blit(heart_image, (883, 786))

                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            action = min(action + 1, 4)
                        elif event.key == pygame.K_a:
                            action = max(action - 1, 1)

            if action == 4:
                pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
                pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
                pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
                pygame.draw.rect(screen, YELLOW, (1220, 760, 280, 80), 6)
                draw_text("БИТВА", 56, ORANGE, 130, 768)
                draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
                draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
                draw_text("ПОЩАДА", 56, YELLOW, 1290, 768)
                screen.blit(heart_image, (1243, 786))

                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            action = min(action + 1, 4)
                        elif event.key == pygame.K_a:
                            action = max(action - 1, 1)
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            menu = False
                            dummy_mercy = True

        # Battle mode with dummy
        if battle_with_dummy:
            screen.blit(load_enemies("dummy_battle"), (580, 250))
            delta = clock.tick(60) / 1000.0

            # Update indicator pos
            if active_scale:
                indicator_pos += indicator_speed * delta

            # blinking indicator
            if blinking:
                current_time = time.time()
                if current_time - blink_start_time >= blink_duration:
                    blinking = False
                else:
                    blink_state = int((current_time - blink_start_time) * 10) % 2 == 0

            screen.blit(battle_scale, (70, 460))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            if indicator_pos >= bar_end:
                battle_with_dummy = False
                menu = True
                dummy_index += 1
                indicator_pos = bar_start

            event_result = handle_events()
            if event_result is False:
                running = False
            elif event_result:
                kill.play()
                active_scale = False
                blinking = True
                blink_start_time = time.time()
                if indicator_pos < 750:
                    b = 2.0 * (indicator_pos - bar_start) / (750 - bar_start)
                elif indicator_pos > 800:
                    b = 2.0 * (bar_end - indicator_pos) / (bar_end - 800)
                else:
                    b = 2.2
                damage = calculate_damage(current_weapon, player_atk, 0, b)

            if active_scale:
                pygame.draw.rect(screen, WHITE, (
                    indicator_pos - indicator_width // 2, bar_y - indicator_height // 2, indicator_width,
                    indicator_height))
            elif blinking:
                dummy_hp -= 0.168
                if damage < 10:
                    draw_text(f"{damage}", 90, RED, 625, 120)
                elif 10 <= damage < 20:
                    draw_text(f"{damage}", 90, RED, 590, 120)
                elif damage >= 20:
                    draw_text(f"{damage}", 90, RED, 600, 120)
                draw_life_bar(screen, 580, 220, 120, 20, dummy_hp, player_hp)
                if blink_state:
                    pygame.draw.rect(screen, WHITE, (
                        indicator_pos - indicator_width // 2, bar_y - indicator_height // 2, indicator_width,
                        indicator_height))
                else:
                    screen.blit(damage_sprite, (640, 280))
            else:
                battle_with_dummy = False
                victory = True

        # Dummy victory
        if victory:
            if victory_start_time is None:
                victory_start_time = time.time()
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, dummy_defeated_mes)

            if dialogue_completed:
                fade_to_music("ruins", 1000)
                score += 1
                player_counter += 1
                victory = False
                dummy = False
                standard = True
                victory_start_time = None
                active_scale = True
                indicator_pos = bar_start

            draw_text(typing_text, 50, WHITE, 120, 475)

        if dummy_action_1:
            screen.blit(load_enemies("dummy_battle"), (580, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
            draw_text("* Манекен", 50, WHITE, 160, 475)
            screen.blit(heart_image, (100, 490))
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN or event.key == pygame.K_z:
                        dummy_action_1 = False
                        dummy_action_2 = True
                    elif event.key == pygame.K_BACKSPACE:
                        dummy_action_1 = False
                        menu = True

        if dummy_action_2:
            screen.blit(load_enemies("dummy_battle"), (580, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
            draw_text("* Оценить", 50, WHITE, 160, 475)
            draw_text("* Говорить", 50, WHITE, 690, 475)
            if talking_dummy == 1:
                screen.blit(heart_image, (100, 490))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            talking_dummy += 1
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            dummy_action_2 = False
                            evaluate = True
                        elif event.key == pygame.K_BACKSPACE:
                            dummy_action_2 = False
                            dummy_action_1 = True

            if talking_dummy == 2:
                screen.blit(heart_image, (630, 490))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_a:
                            talking_dummy -= 1
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            dummy_action_2 = False
                            talk = True
                        elif event.key == pygame.K_BACKSPACE:
                            dummy_action_2 = False
                            dummy_action_1 = True

        if evaluate:
            screen.blit(load_enemies("dummy_battle"), (580, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            if dummy_index < 8:
                dialogue_completed = update_typing_text_with_delay(delta_time, dummy_mes_2)
            else:
                dialogue_completed = update_typing_text_with_delay(delta_time, dummy_mes_4)

            if dialogue_completed:
                if dummy_index < 8:
                    dummy_index += 1
                    evaluate = False
                    dummy_action_2 = True
                else:
                    dummy = False
                    evaluate = False
                    standard = True
                    mercy += 1
                    player_counter += 1
                    fade_to_music("ruins", 1000)

            draw_text(typing_text, 50, WHITE, 120, 475)

        if talk:
            screen.blit(load_enemies("dummy_battle"), (580, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, dummy_mes_1)

            if dialogue_completed:
                dummy = False
                talk = False
                standard = True
                mercy += 1
                player_counter += 1
                fade_to_music("ruins", 1000)

            draw_text(typing_text, 50, WHITE, 120, 475)

        if dummy_mercy:
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            if dummy_index < 8:
                dialogue_completed = update_typing_text_with_delay(delta_time, dummy_mes_3)
            else:
                dialogue_completed = update_typing_text_with_delay(delta_time, dummy_mes_4)

            if dialogue_completed:
                if dummy_index < 8:
                    dummy_index += 1
                    dummy_mercy = False
                    menu = True
                else:
                    dummy = False
                    dummy_mercy = False
                    standard = True
                    mercy += 1
                    player_counter += 1
                    fade_to_music("ruins", 1000)

            draw_text(typing_text, 50, WHITE, 120, 475)

    # Battle with first Froggit
    if froggit1:
        # Быстрая обработка событий
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        fade_to_music("anticipation", 1000)
        screen.fill(BLACK)
        pygame.draw.rect(screen, WHITE, (60, 450, 1440, 255), 10)
        pygame.draw.rect(screen, DARK_GREEN, (20, 20, 1500, 420), 2)
        pygame.draw.rect(screen, DARK_GREEN, (270, 20, 250, 420), 2)
        pygame.draw.rect(screen, DARK_GREEN, (520, 20, 250, 420), 2)
        pygame.draw.rect(screen, DARK_GREEN, (1020, 20, 250, 420), 2)
        pygame.draw.rect(screen, DARK_GREEN, (20, 230, 1500, 210), 2)
        draw_text(name, 35, WHITE, 50, 710)
        draw_text(f"lvl {current_lvl}", 35, WHITE, 330, 710)
        draw_text("HP", 35, WHITE, 600, 710)
        draw_life_bar(screen, 660, 715, 50, 30, current_hp, player_hp)
        if current_hp >= 10:
            draw_text(f"{current_hp} / {player_hp}", 35, WHITE, 735, 710)
        if current_hp < 10:
            draw_text(f"0{current_hp} / {player_hp}", 35, WHITE, 735, 710)

        # Main menu with Froggit
        if menu:
            draw_text("* Фроггит напал на вас!", 50, WHITE, 120, 475)
            screen.blit(load_enemies("froggit"), (580, 250))

            if action == 1:
                pygame.draw.rect(screen, YELLOW, (60, 760, 250, 80), 6)
                pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
                pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
                pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
                draw_text("БИТВА", 56, YELLOW, 130, 768)
                draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
                draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
                draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
                screen.blit(heart_image, (83, 786))

                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            action = min(action + 1, 4)
                        elif event.key == pygame.K_a:
                            action = max(action - 1, 1)
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            menu = False
                            battle_with_froggit = True

            if action == 2:
                pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
                pygame.draw.rect(screen, YELLOW, (445, 760, 280, 80), 6)
                pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
                pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
                draw_text("БИТВА", 56, ORANGE, 130, 768)
                draw_text("ДЕЙСТВ", 56, YELLOW, 515, 768)
                draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
                draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
                screen.blit(heart_image, (468, 786))

                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            action = min(action + 1, 4)
                        elif event.key == pygame.K_a:
                            action = max(action - 1, 1)
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            menu = False
                            froggit_action_1 = True

            if action == 3:
                pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
                pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
                pygame.draw.rect(screen, YELLOW, (860, 760, 220, 80), 6)
                pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
                draw_text("БИТВА", 56, ORANGE, 130, 768)
                draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
                draw_text("ВЕЩИ", 56, YELLOW, 930, 768)
                draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
                screen.blit(heart_image, (883, 786))

                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            action = min(action + 1, 4)
                        elif event.key == pygame.K_a:
                            action = max(action - 1, 1)

            if action == 4:
                pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
                pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
                pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
                pygame.draw.rect(screen, YELLOW, (1220, 760, 280, 80), 6)
                draw_text("БИТВА", 56, ORANGE, 130, 768)
                draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
                draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
                draw_text("ПОЩАДА", 56, YELLOW, 1290, 768)
                screen.blit(heart_image, (1243, 786))

                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            action = min(action + 1, 4)
                        elif event.key == pygame.K_a:
                            action = max(action - 1, 1)
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            menu = False
                            froggit_mercy = True

        # Battle mode with Froggit
        if battle_with_froggit:
            event_result = None
            if b != 2.2:
                screen.blit(load_enemies("froggit"), (580, 250))
            else:
                screen.blit(load_enemies("froggit_dead"), (580, 250))
            delta = clock.tick(60) / 1000.0

            # Update indicator pos
            if active_scale:
                indicator_pos += indicator_speed * delta

            # blinking indicator
            if blinking:
                current_time = time.time()
                if current_time - blink_start_time >= blink_duration:
                    blinking = False
                else:
                    blink_state = int((current_time - blink_start_time) * 10) % 2 == 0

            screen.blit(battle_scale, (70, 460))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            if indicator_pos >= bar_end:
                battle_with_froggit = False
                menu = True
                indicator_pos = bar_start

            event_result = handle_events()
            if event_result is False:
                running = False
            elif event_result:
                kill.play()
                active_scale = False
                blinking = True
                blink_start_time = time.time()
                if indicator_pos < 750:
                    b = 2.0 * (indicator_pos - bar_start) / (750 - bar_start)
                elif indicator_pos > 800:
                    b = 2.0 * (bar_end - indicator_pos) / (bar_end - 800)
                else:
                    b = 2.2
                damage = calculate_damage(current_weapon, player_atk, 1, b)

            if active_scale:
                pygame.draw.rect(screen, WHITE, (
                    indicator_pos - indicator_width // 2, bar_y - indicator_height // 2, indicator_width,
                    indicator_height))
            elif blinking:
                weak_froggit_hp -= b * 0.0764
                if damage < 10:
                    draw_text(f"{damage}", 90, RED, 630, 120)
                elif 10 <= damage < 20:
                    draw_text(f"{damage}", 90, RED, 600, 120)
                elif damage >= 20:
                    draw_text(f"{damage}", 90, RED, 610, 120)
                draw_life_bar(screen, 580, 220, 140, 20, weak_froggit_hp, max_weak_froggit_hp)
                if blink_state:
                    pygame.draw.rect(screen, WHITE, (
                        indicator_pos - indicator_width // 2, bar_y - indicator_height // 2, indicator_width,
                        indicator_height))
                else:
                    screen.blit(damage_sprite, (640, 280))
            else:
                if b == 2.2:
                    exp += 10
                    money += 20
                    current_lvl = calculate_lvl(exp)
                    player_hp, player_atk, player_def = calculate_stats(current_lvl)
                    battle_with_froggit = False
                    victory = True
                else:
                    froggit_end = time.time()
                    battle_with_froggit = False
                    toriel_coming = True
                    active_scale = True
                    indicator_pos = bar_start

        # Froggit victory
        if victory:
            if victory_start_time is None:
                victory_start_time = time.time()
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, froggit_defeated_mes)

            if dialogue_completed:
                fade_to_music("ruins", 1000)
                score += 1
                player_counter += 1
                victory = False
                froggit1 = False
                froggit_defied = True
                standard = True
                victory_start_time = None
                active_scale = True
                indicator_pos = bar_start

            draw_text(typing_text, 50, WHITE, 120, 475)

        if froggit_action_1:
            screen.blit(load_enemies("froggit"), (580, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
            draw_text("* Фроггит", 50, WHITE, 160, 475)
            screen.blit(heart_image, (100, 490))
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN or event.key == pygame.K_z:
                        froggit_action_1 = False
                        froggit_action_2 = True
                    elif event.key == pygame.K_BACKSPACE:
                        froggit_action_1 = False
                        menu = True

        if froggit_action_2:
            screen.blit(load_enemies("froggit"), (580, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
            draw_text("* Оценить", 50, WHITE, 160, 475)
            draw_text("* Комплимент", 50, WHITE, 690, 475)
            draw_text("* Угрожать", 50, WHITE, 160, 545)
            if talking_froggit == 1:
                screen.blit(heart_image, (100, 490))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            talking_froggit += 1
                        elif event.key == pygame.K_s:
                            talking_froggit += 2
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            froggit_action_2 = False
                            evaluate_froggit = True
                        elif event.key == pygame.K_BACKSPACE:
                            froggit_action_2 = False
                            froggit_action_1 = True

            if talking_froggit == 2:
                screen.blit(heart_image, (630, 490))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_a:
                            talking_froggit -= 1
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            froggit_action_2 = False
                            compliment_froggit = True
                        elif event.key == pygame.K_BACKSPACE:
                            froggit_action_2 = False
                            froggit_action_1 = True

            if talking_froggit == 3:
                screen.blit(heart_image, (100, 560))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_w:
                            talking_froggit -= 2
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            froggit_action_2 = False
                            threaten_froggit = True
                        elif event.key == pygame.K_BACKSPACE:
                            froggit_action_2 = False
                            froggit_action_1 = True

        if evaluate_froggit:
            screen.blit(load_enemies("froggit"), (580, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, froggit_mes_1)

            if dialogue_completed:
                froggit_end = time.time()
                evaluate_froggit = False
                toriel_coming = True

            draw_text(typing_text, 50, WHITE, 120, 475)

        if compliment_froggit:
            screen.blit(load_enemies("froggit"), (580, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, froggit_mes_2)

            if dialogue_completed:
                froggit_end = time.time()
                compliment_froggit = False
                toriel_coming = True

            draw_text(typing_text, 50, WHITE, 120, 475)

        if threaten_froggit:
            screen.blit(load_enemies("froggit"), (580, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, froggit_mes_3)

            if dialogue_completed:
                froggit_end = time.time()
                threaten_froggit = False
                toriel_coming = True

            draw_text(typing_text, 50, WHITE, 120, 475)

        if froggit_mercy:
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, "")

            if dialogue_completed:
                froggit_end = time.time()
                threaten_froggit = False
                toriel_coming = True

            draw_text(typing_text, 50, WHITE, 120, 475)

        if toriel_coming:
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
            current_time = time.time()
            if current_time - froggit_end <= 1.0:
                screen.blit(load_enemies("froggit"), (froggit_battle_pos_x, froggit_battle_pos_y-15))
            elif 1.0 < current_time - froggit_end <= 3.0:
                screen.blit(load_enemies("froggit"), (froggit_battle_pos_x, froggit_battle_pos_y-15))
                screen.blit(toriel_froggit, (toriel_battle_pos_x, toriel_battle_pos_y))
                if toriel_battle_pos_x >= 1156:
                    toriel_battle_pos_x -= 6
            elif 3.0 < current_time - froggit_end <= 5.5:
                screen.blit(load_enemies("froggit_scared"), (froggit_battle_pos_x, froggit_battle_pos_y))
                screen.blit(toriel_froggit, (toriel_battle_pos_x, toriel_battle_pos_y))
                if froggit_battle_pos_x >= -170:
                    froggit_battle_pos_x -= 9
            elif current_time - froggit_end > 5.5:
                screen.blit(toriel_froggit, (toriel_battle_pos_x, toriel_battle_pos_y))
                delta_time = clock.tick(60) / 1000.0
                dialogue_completed = update_typing_text_with_delay(delta_time, dummy_defeated_mes)
                if dialogue_completed:
                    froggit1 = False
                    froggit_defied = True
                    toriel_coming = False
                    standard = True
                    mercy += 1
                    player_counter += 1
                    fade_to_music("ruins", 1000)

                draw_text(typing_text, 50, WHITE, 120, 475)

    # Battle with noone
    if but_noone_comes:
        # Быстрая обработка событий
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill(BLACK)
        pygame.draw.rect(screen, WHITE, (60, 450, 1440, 255), 10)
        pygame.draw.rect(screen, DARK_GREEN, (20, 20, 1500, 420), 2)
        pygame.draw.rect(screen, DARK_GREEN, (270, 20, 250, 420), 2)
        pygame.draw.rect(screen, DARK_GREEN, (520, 20, 250, 420), 2)
        pygame.draw.rect(screen, DARK_GREEN, (1020, 20, 250, 420), 2)
        pygame.draw.rect(screen, DARK_GREEN, (20, 230, 1500, 210), 2)
        draw_text(name, 35, WHITE, 50, 710)
        draw_text(f"lvl {current_lvl}", 35, WHITE, 330, 710)
        draw_text("HP", 35, WHITE, 600, 710)
        draw_life_bar(screen, 660, 715, 50, 30, current_hp, player_hp)
        if current_hp >= 10:
            draw_text(f"{current_hp} / {player_hp}", 35, WHITE, 735, 710)
        if current_hp < 10:
            draw_text(f"0{current_hp} / {player_hp}", 35, WHITE, 735, 710)

        delta_time = clock.tick(60) / 1000.0
        dialogue_completed = update_typing_text_with_delay(delta_time, ["* Но никто не пришел..."])

        if dialogue_completed:
            but_noone_comes = False
            standard = True

        draw_text(typing_text, 50, WHITE, 120, 475)

    # Battle with Froggit
    if froggit:
        # Быстрая обработка событий
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        fade_to_music("anticipation", 1000)
        screen.fill(BLACK)
        if froggit_attacking:
            pygame.draw.rect(screen, WHITE, (580, 460, 380, 250), 8)
        else:
            pygame.draw.rect(screen, WHITE, (60, 450, 1440, 255), 10)
        pygame.draw.rect(screen, DARK_GREEN, (20, 20, 1500, 420), 2)
        pygame.draw.rect(screen, DARK_GREEN, (270, 20, 250, 420), 2)
        pygame.draw.rect(screen, DARK_GREEN, (520, 20, 250, 420), 2)
        pygame.draw.rect(screen, DARK_GREEN, (1020, 20, 250, 420), 2)
        pygame.draw.rect(screen, DARK_GREEN, (20, 230, 1500, 210), 2)
        draw_text(name, 35, WHITE, 50, 710)
        draw_text(f"lvl {current_lvl}", 35, WHITE, 330, 710)
        draw_text("HP", 35, WHITE, 600, 710)
        draw_life_bar(screen, 660, 715, 50, 30, current_hp, player_hp)
        if current_hp >= 10:
            draw_text(f"{current_hp} / {player_hp}", 35, WHITE, 735, 710)
        if current_hp < 10:
            draw_text(f"0{current_hp} / {player_hp}", 35, WHITE, 735, 710)

        # Main menu with Froggit
        if menu:
            draw_text("* Фроггит подпрыгнул ближе!", 50, WHITE, 120, 475)
            screen.blit(load_enemies("froggit"), (580, 250))

            if action == 1:
                pygame.draw.rect(screen, YELLOW, (60, 760, 250, 80), 6)
                pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
                pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
                pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
                draw_text("БИТВА", 56, YELLOW, 130, 768)
                draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
                draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
                draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
                screen.blit(heart_image, (83, 786))

                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            action = min(action + 1, 4)
                        elif event.key == pygame.K_a:
                            action = max(action - 1, 1)
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            menu = False
                            battle_with_froggit = True

            if action == 2:
                pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
                pygame.draw.rect(screen, YELLOW, (445, 760, 280, 80), 6)
                pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
                pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
                draw_text("БИТВА", 56, ORANGE, 130, 768)
                draw_text("ДЕЙСТВ", 56, YELLOW, 515, 768)
                draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
                draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
                screen.blit(heart_image, (468, 786))

                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            action = min(action + 1, 4)
                        elif event.key == pygame.K_a:
                            action = max(action - 1, 1)
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            menu = False
                            froggit_action_1 = True

            if action == 3:
                pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
                pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
                pygame.draw.rect(screen, YELLOW, (860, 760, 220, 80), 6)
                pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
                draw_text("БИТВА", 56, ORANGE, 130, 768)
                draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
                draw_text("ВЕЩИ", 56, YELLOW, 930, 768)
                draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
                screen.blit(heart_image, (883, 786))

                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            action = min(action + 1, 4)
                        elif event.key == pygame.K_a:
                            action = max(action - 1, 1)
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            menu = False
                            froggit_things = True

            if action == 4:
                pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
                pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
                pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
                pygame.draw.rect(screen, YELLOW, (1220, 760, 280, 80), 6)
                draw_text("БИТВА", 56, ORANGE, 130, 768)
                draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
                draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
                draw_text("ПОЩАДА", 56, YELLOW, 1290, 768)
                screen.blit(heart_image, (1243, 786))

                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            action = min(action + 1, 4)
                        elif event.key == pygame.K_a:
                            action = max(action - 1, 1)
                        elif (event.key == pygame.K_RETURN or event.key == pygame.K_z):
                            menu = False
                            froggit_mercy = True

        # Battle mode with Froggit
        if battle_with_froggit:
            event_result = None
            screen.blit(load_enemies("froggit"), (580, 250))
            delta = clock.tick(60) / 1000.0

            # Update indicator pos
            if active_scale:
                indicator_pos += indicator_speed * delta

            # blinking indicator
            if blinking:
                current_time = time.time()
                if current_time - blink_start_time >= blink_duration:
                    blinking = False
                else:
                    blink_state = int((current_time - blink_start_time) * 10) % 2 == 0

            screen.blit(battle_scale, (70, 460))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            if indicator_pos >= bar_end:
                battle_with_froggit = False
                menu = True
                indicator_pos = bar_start

            event_result = handle_events()
            if event_result is False:
                running = False
            elif event_result:
                kill.play()
                active_scale = False
                blinking = True
                blink_start_time = time.time()
                if indicator_pos < 750:
                    b = 2.0 * (indicator_pos - bar_start) / (750 - bar_start)
                elif indicator_pos > 800:
                    b = 2.0 * (bar_end - indicator_pos) / (bar_end - 800)
                else:
                    b = 2.2
                damage = calculate_damage(current_weapon, player_atk, 4, b)

            if active_scale:
                pygame.draw.rect(screen, WHITE, (
                    indicator_pos - indicator_width // 2, bar_y - indicator_height // 2, indicator_width,
                    indicator_height))
            elif blinking:
                froggit_hp -= b * 0.053
                if damage < 10:
                    draw_text(f"{damage}", 90, RED, 630, 120)
                elif 10 <= damage < 20:
                    draw_text(f"{damage}", 90, RED, 600, 120)
                elif damage >= 20:
                    draw_text(f"{damage}", 90, RED, 610, 120)
                draw_life_bar(screen, 580, 220, 140, 20, froggit_hp, max_froggit_hp)
                if blink_state:
                    pygame.draw.rect(screen, WHITE, (
                        indicator_pos - indicator_width // 2, bar_y - indicator_height // 2, indicator_width,
                        indicator_height))
                else:
                    screen.blit(damage_sprite, (640, 280))
            else:
                if froggit_hp <= 0:
                    exp += 3
                    money += 2
                    current_lvl = calculate_lvl(exp)
                    player_hp, player_atk, player_def = calculate_stats(current_lvl)
                    battle_with_froggit = False
                    victory = True
                else:
                    froggit_end = time.time()
                    battle_with_froggit = False
                    froggit_attacking = True
                    active_scale = True
                    indicator_pos = bar_start

        # Froggit victory
        if victory:
            if victory_start_time is None:
                victory_start_time = time.time()
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, froggit_defeated_mes_main)

            if dialogue_completed:
                fade_to_music("ruins", 1000)
                score += 1
                player_counter += 1
                victory = False
                froggit = False
                froggit_defied = True
                standard = True
                victory_start_time = None
                active_scale = True
                indicator_pos = bar_start
                ruins_genocide_counter += 1

            draw_text(typing_text, 50, WHITE, 120, 475)

        if froggit_things:
            screen.blit(load_enemies("froggit"), (580, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            if froggit_things_action == 1:
                draw_text("СТРАНИЦА 1", 50, WHITE, 1050, 620)
                if len(inventory) >= 1:
                    draw_text(f"{inventory[0]['name']}", 50, WHITE, 160, 475)
                if len(inventory) >= 2:
                    draw_text(f"{inventory[1]['name']}", 50, WHITE, 160, 535)
                if len(inventory) >= 3:
                    draw_text(f"{inventory[2]['name']}", 50, WHITE, 780, 475)
                if len(inventory) >= 4:
                    draw_text(f"{inventory[3]['name']}", 50, WHITE, 780, 535)

                if froggit_selected_thing == 1:
                    screen.blit(heart_image, (100, 490))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_s and len(inventory) >= 2:
                                froggit_selected_thing += 1
                            elif event.key == pygame.K_d and len(inventory) >= 3:
                                froggit_selected_thing += 2
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                froggit_things = False
                                menu = True

                if froggit_selected_thing == 2:
                    screen.blit(heart_image, (100, 550))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_w:
                                froggit_selected_thing -= 1
                            elif event.key == pygame.K_d and len(inventory) >= 4:
                                froggit_selected_thing += 2
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                froggit_things = False
                                menu = True

                if froggit_selected_thing == 3:
                    screen.blit(heart_image, (720, 490))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_a:
                                froggit_selected_thing -= 2
                            elif event.key == pygame.K_s and len(inventory) >= 4:
                                froggit_selected_thing += 1
                            elif event.key == pygame.K_d and len(inventory) >= 5:
                                froggit_selected_thing += 2
                                froggit_things_action = 2
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                froggit_things = False
                                menu = True

                if froggit_selected_thing == 4:
                    screen.blit(heart_image, (720, 550))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_w:
                                froggit_selected_thing -= 1
                            elif event.key == pygame.K_a:
                                froggit_selected_thing -= 2
                            elif event.key == pygame.K_d and len(inventory) >= 5:
                                froggit_selected_thing += 1
                                froggit_things_action = 2
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                froggit_things = False
                                menu = True

            if froggit_things_action == 2:
                draw_text("СТРАНИЦА 2", 50, WHITE, 1050, 620)
                if len(inventory) >= 5:
                    draw_text(f"{inventory[4]['name']}", 50, WHITE, 160, 475)
                if len(inventory) >= 6:
                    draw_text(f"{inventory[5]['name']}", 50, WHITE, 160, 535)
                if len(inventory) >= 7:
                    draw_text(f"{inventory[6]['name']}", 50, WHITE, 780, 475)
                if len(inventory) >= 8:
                    draw_text(f"{inventory[7]['name']}", 50, WHITE, 780, 535)

                if froggit_selected_thing == 5:
                    screen.blit(heart_image, (100, 490))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_s and len(inventory) >= 6:
                                froggit_selected_thing += 1
                            elif event.key == pygame.K_d and len(inventory) >= 7:
                                froggit_selected_thing += 2
                            elif event.key == pygame.K_a:
                                froggit_selected_thing -= 1
                                froggit_things_action = 1
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                froggit_things = False
                                menu = True

                if froggit_selected_thing == 6:
                    screen.blit(heart_image, (100, 550))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_w:
                                froggit_selected_thing -= 1
                            elif event.key == pygame.K_d and len(inventory) >= 8:
                                froggit_selected_thing += 2
                            elif event.key == pygame.K_a:
                                froggit_selected_thing -= 2
                                froggit_things_action = 1
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                froggit_things = False
                                menu = True

                if froggit_selected_thing == 7:
                    screen.blit(heart_image, (720, 490))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_a:
                                froggit_selected_thing -= 2
                            elif event.key == pygame.K_s and len(inventory) >= 8:
                                froggit_selected_thing += 1
                            elif event.key == pygame.K_d and len(inventory) >= 7:
                                froggit_selected_thing += 2
                                froggit_things_action = 2
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                froggit_things = False
                                menu = True

                if froggit_selected_thing == 8:
                    screen.blit(heart_image, (720, 550))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_w:
                                froggit_selected_thing -= 1
                            elif event.key == pygame.K_a:
                                froggit_selected_thing -= 2
                            elif event.key == pygame.K_d and len(inventory) >= 7:
                                froggit_selected_thing += 1
                                froggit_things_action = 2
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                froggit_things = False
                                menu = True

            if froggit_thing_used:
                delta_time = clock.tick(60) / 1000.0

                if inventory[froggit_selected_thing - 1]["type"] == "food":
                    string = [f"{inventory[0]['name']} была съедена."]
                else:
                    string = [f"{inventory[0]['name']} было экипировано."]

                dialogue_completed = update_typing_text_with_delay(delta_time, string)

                if dialogue_completed:
                    if inventory[froggit_selected_thing - 1]["type"] == "food":
                        current_hp = min(player_hp, current_hp + inventory[froggit_selected_thing - 1]["value"])
                    elif inventory[froggit_selected_thing - 1]["type"] == "weapon":
                        current_weapon = inventory[froggit_selected_thing - 1]["value"]
                    else:
                        current_armor = inventory[froggit_selected_thing - 1]["value"]
                    remove_item_from_inventory(inventory, inventory[froggit_selected_thing - 1]["name"], 1)
                    froggit_thing_used = False
                    froggit_selected_thing = 1
                    froggit_things_action = 1
                    froggit_things = False
                    froggit_attacking = True

                draw_text(typing_text, 50, WHITE, 120, 475)

        if froggit_action_1:
            screen.blit(load_enemies("froggit"), (580, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
            draw_text("* Фроггит", 50, WHITE, 160, 475)
            screen.blit(heart_image, (100, 490))
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN or event.key == pygame.K_z:
                        froggit_action_1 = False
                        froggit_action_2 = True
                    elif event.key == pygame.K_BACKSPACE:
                        froggit_action_1 = False
                        menu = True

        if froggit_action_2:
            screen.blit(load_enemies("froggit"), (580, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
            draw_text("* Оценить", 50, WHITE, 160, 475)
            draw_text("* Комплимент", 50, WHITE, 690, 475)
            draw_text("* Угрожать", 50, WHITE, 160, 545)
            if talking_froggit == 1:
                screen.blit(heart_image, (100, 490))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            talking_froggit += 1
                        elif event.key == pygame.K_s:
                            talking_froggit += 2
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            froggit_action_2 = False
                            evaluate_froggit = True
                        elif event.key == pygame.K_BACKSPACE:
                            froggit_action_2 = False
                            froggit_action_1 = True

            if talking_froggit == 2:
                screen.blit(heart_image, (630, 490))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_a:
                            talking_froggit -= 1
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            froggit_action_2 = False
                            compliment_froggit = True
                        elif event.key == pygame.K_BACKSPACE:
                            froggit_action_2 = False
                            froggit_action_1 = True

            if talking_froggit == 3:
                screen.blit(heart_image, (100, 560))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_w:
                            talking_froggit -= 2
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            froggit_action_2 = False
                            threaten_froggit = True
                        elif event.key == pygame.K_BACKSPACE:
                            froggit_action_2 = False
                            froggit_action_1 = True

        if evaluate_froggit:
            screen.blit(load_enemies("froggit"), (580, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, froggit_mes_1)

            if dialogue_completed:
                froggit_end = time.time()
                evaluate_froggit = False
                froggit_attacking = True

            draw_text(typing_text, 50, WHITE, 120, 475)

        if compliment_froggit:
            screen.blit(load_enemies("froggit"), (580, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, froggit_mes_2)

            if dialogue_completed:
                froggit_end = time.time()
                compliment_froggit = False
                froggit_attacking = True
                unlock_froggit_mercy = True

            draw_text(typing_text, 50, WHITE, 120, 475)

        if threaten_froggit:
            screen.blit(load_enemies("froggit"), (580, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, froggit_mes_3)

            if dialogue_completed:
                froggit_end = time.time()
                threaten_froggit = False
                froggit_attacking = True
                unlock_froggit_mercy = True

            draw_text(typing_text, 50, WHITE, 120, 475)

        if froggit_mercy:
            screen.blit(load_enemies("froggit"), (580, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
            if unlock_froggit_mercy:
                draw_text("* Пощадить", 50, YELLOW, 160, 475)
            else:
                draw_text("* Пощадить", 50, WHITE, 160, 475)
            draw_text("* Сбежать", 50, WHITE, 160, 545)

            if mercy_froggit_action == 1:
                screen.blit(heart_image, (100, 490))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_s:
                            mercy_froggit_action += 1
                        elif (event.key == pygame.K_RETURN or event.key == pygame.K_z) and unlock_froggit_mercy:
                            froggit_mercy = False
                            done_mercy = True
                        elif event.key == pygame.K_BACKSPACE:
                            froggit_mercy = False
                            menu = True

            if mercy_froggit_action == 2:
                screen.blit(heart_image, (100, 560))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_w:
                            mercy_froggit_action -= 1
                        elif (event.key == pygame.K_RETURN or event.key == pygame.K_z) and get_armor_name(current_armor) == "Бинт":
                            froggit_mercy = False
                            run_away_from_froggit = True
                            blink_start_time = time.time()
                            mercy_froggit_action = 1
                        elif event.key == pygame.K_BACKSPACE:
                            froggit_mercy = False
                            menu = True

        if froggit_attacking:
            screen.blit(load_enemies("froggit"), (580, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            # Move the soul
            if keys[pygame.K_a] and heart_pos[0] > 590:
                heart_pos[0] -= heart_speed
            if keys[pygame.K_d] and heart_pos[0] < 920:
                heart_pos[0] += heart_speed
            if keys[pygame.K_w] and heart_pos[1] > 470:
                heart_pos[1] -= heart_speed
            if keys[pygame.K_s] and heart_pos[1] < 670:
                heart_pos[1] += heart_speed

            # Draw the soul
            screen.blit(heart_image, heart_pos)

            if not attack_chosen:
                froggit_attack = random.choice([1, 2])
                attack_chosen = True

            if froggit_attack == 1 and wave_active:
                delta_time = clock.tick(60) / 1000.0
                dialogue_completed = update_typing_text_without_delay(delta_time, froggit_atk_mes)
                screen.blit(dialogue_cloud, (730, 250))

                if dialogue_completed:
                    obstacles.clear()
                    center_x, center_y = heart_pos[0], heart_pos[1]
                    for _ in range(5):
                        x = random.randint(400, 1140)
                        y = 100
                        obstacles.append({
                            "x": x,
                            "y": y,
                            "target_x": center_x,
                            "target_y": center_y,
                            "speed": 0.1,
                            "state": 0,
                            "last_toggle": pygame.time.get_ticks()
                        })
                    wave_active = False
                    wave_start_time = pygame.time.get_ticks()
                    last_spawn_time = wave_start_time

                draw_text(typing_text, 26, BLACK, 800, 265)

            if froggit_attack == 1 and not wave_active:
                current_time = pygame.time.get_ticks()

                if current_time - last_spawn_time >= spawn_interval:
                    last_spawn_time = current_time
                    wave_count += 1

                    center_x, center_y = heart_pos[0], heart_pos[1]
                    for _ in range(5):
                        x = random.randint(400, 1140)
                        y = 100
                        obstacles.append({
                            "x": x,
                            "y": y,
                            "target_x": center_x,
                            "target_y": center_y,
                            "speed": 0.1,
                            "state": 0,
                            "last_toggle": pygame.time.get_ticks(),
                            "wave": wave_count
                        })

                all_collide = False
                enemies_reached_target = 0

                for obs in obstacles[:]:
                    current_time = pygame.time.get_ticks()

                    if current_time - wave_start_time < 4000:
                        dx = heart_pos[0] - obs["x"]
                        dy = heart_pos[1] - obs["y"]
                    else:
                        dx = obs["target_x"] - obs["x"]
                        dy = obs["target_y"] - obs["y"]

                    obs["speed"] += 0.03
                    dist = math.hypot(dx, dy)
                    if dist > 0:
                        obs["x"] += (dx / dist) * obs["speed"]
                        obs["y"] += (dy / dist) * obs["speed"]

                    if current_time - obs["last_toggle"] > 50:
                        obs["state"] = 1 - obs["state"]
                        obs["last_toggle"] = current_time

                    if obs["state"] == 0:
                        image_to_draw = froggit_atk_11
                    else:
                        image_to_draw = froggit_atk_12

                    heart_rect = pygame.Rect(heart_pos[0], heart_pos[1], heart_image.get_width(),
                                             heart_image.get_height())

                    rect = image_to_draw.get_rect(center=(obs["x"], obs["y"]))
                    screen.blit(image_to_draw, rect.topleft)

                    if rect.colliderect(heart_rect):
                        current_hp = max(0, current_hp - 3)
                        all_collide = True

                    if dist < 5:
                        enemies_reached_target += 1
                        obstacles.remove(obs)

                if current_hp == 0:
                    froggit_attacking = False
                    fade_to_music("ruins", 1000)
                    froggit = False
                    standard = True
                    all_collide = False
                    wave_active = True
                    attack_chosen = False

                if all_collide:
                    obstacles.clear()

                if current_time - wave_start_time >= 7000:
                    froggit_attacking = False
                    menu = True
                    all_collide = False
                    wave_active = True
                    attack_chosen = False
                    obstacles.clear()

            if froggit_attack == 2 and wave_active:
                delta_time = clock.tick(60) / 1000.0
                dialogue_completed = update_typing_text_without_delay(delta_time, froggit_atk_mes)
                screen.blit(dialogue_cloud, (730, 250))

                if dialogue_completed:
                    froggit_attack_2 = {
                        'initialized': False,
                        'start_time': 0,
                        'start_pos': (880, 658),
                        'vertex_pos': (750, 350),
                        'end_pos': (580, 658),
                        'phase': 'waiting'
                    }
                    wave_active = False

                draw_text(typing_text, 26, BLACK, 800, 265)

            if froggit_attack == 2 and not wave_active:
                current_time = pygame.time.get_ticks()

                if not froggit_attack_2['initialized']:
                    froggit_attack_2['initialized'] = True
                    froggit_attack_2['start_time'] = current_time
                    froggit_attack_2['start_pos'] = (880, 658)
                    froggit_attack_2['vertex_pos'] = (750, 350)
                    froggit_attack_2['end_pos'] = (580, 658)
                    froggit_attack_2['phase'] = "waiting"
                    froggit_attack_2['progress'] = 0.0

                if current_time - froggit_attack_2['start_time'] < 3000:
                    froggit_attack_2['phase'] = "waiting"
                    screen.blit(froggit_atk_21, (880, 658))

                elif froggit_attack_2['phase'] != "finished":
                    froggit_attack_2['phase'] = "moving"

                    move_duration = 2000
                    elapsed_move_time = current_time - (froggit_attack_2['start_time'] + 3000)
                    froggit_attack_2['progress'] = min(elapsed_move_time / move_duration, 1.0)

                    start_x, start_y = froggit_attack_2['start_pos']
                    vertex_x, vertex_y = froggit_attack_2['vertex_pos']
                    end_x, end_y = froggit_attack_2['end_pos']

                    t = froggit_attack_2['progress']
                    x = (1 - t) ** 2 * start_x + 2 * (1 - t) * t * vertex_x + t ** 2 * end_x
                    y = (1 - t) ** 2 * start_y + 2 * (1 - t) * t * vertex_y + t ** 2 * end_y

                    screen.blit(froggit_atk_22, (x, y))

                    heart_rect = pygame.Rect(heart_pos[0], heart_pos[1], heart_image.get_width(),
                                             heart_image.get_height())
                    rect = froggit_atk_22.get_rect(topleft=(x, y))

                    if rect.colliderect(heart_rect) and not all_collide:
                        current_hp = max(0, current_hp - 3)
                        all_collide = True

                    if current_hp == 0:
                        froggit_attacking = False
                        fade_to_music("ruins", 1000)
                        froggit = False
                        standard = True
                        all_collide = False
                        wave_active = True
                        attack_chosen = False

                    if froggit_attack_2['progress'] >= 1.0:
                        froggit_attack_2['phase'] = "finished"
                        froggit_attacking = False
                        wave_active = True
                        all_collide = False
                        attack_chosen = False
                        menu = True
                        froggit_attack_2['initialized'] = False

        if done_mercy:
            screen.blit(load_enemies("froggit"), (580, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, froggit_mercy_mes_main)

            if dialogue_completed:
                exp += 0
                money += 2
                done_mercy = False
                froggit = False
                fade_to_music("ruins", 1000)
                standard = True
                ruins_pacifist_counter += 1

            draw_text(typing_text, 50, WHITE, 120, 475)

        if run_away_from_froggit:
            screen.blit(load_enemies("froggit"), (580, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
            draw_text("* Удалось сбежать...", 50, WHITE, 160, 475)
            current_time = time.time()
            blink_state = int((current_time - blink_start_time) * 4) % 2 == 0

            if blink_state:
                screen.blit(soul_run_1, (soul_run_start_pos_x, soul_run_start_pos_y))
            else:
                screen.blit(soul_run_2, (soul_run_start_pos_x, soul_run_start_pos_y))

            if soul_run_start_pos_x > -50:
                soul_run_start_pos_x -= 1
            else:
                run_away_from_froggit = False
                froggit = False
                fade_to_music("ruins", 1000)
                standard = True
                soul_run_start_pos_x = 100

    # Battle with Whimsum
    if whimsun:
        # Быстрая обработка событий
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        fade_to_music("anticipation", 1000)
        screen.fill(BLACK)
        if whimsun_attacking:
            pygame.draw.rect(screen, WHITE, (580, 460, 380, 250), 8)
        else:
            pygame.draw.rect(screen, WHITE, (60, 450, 1440, 255), 10)
        pygame.draw.rect(screen, DARK_GREEN, (20, 20, 1500, 420), 2)
        pygame.draw.rect(screen, DARK_GREEN, (270, 20, 250, 420), 2)
        pygame.draw.rect(screen, DARK_GREEN, (520, 20, 250, 420), 2)
        pygame.draw.rect(screen, DARK_GREEN, (1020, 20, 250, 420), 2)
        pygame.draw.rect(screen, DARK_GREEN, (20, 230, 1500, 210), 2)
        draw_text(name, 35, WHITE, 50, 710)
        draw_text(f"lvl {current_lvl}", 35, WHITE, 330, 710)
        draw_text("HP", 35, WHITE, 600, 710)
        draw_life_bar(screen, 660, 715, 50, 30, current_hp, player_hp)
        if current_hp >= 10:
            draw_text(f"{current_hp} / {player_hp}", 35, WHITE, 735, 710)
        if current_hp < 10:
            draw_text(f"0{current_hp} / {player_hp}", 35, WHITE, 735, 710)

        # Main menu with Whimsun
        if menu:
            if whimsun_threaten:
                draw_text("* Вимсан учащённо дышит.", 50, WHITE, 120, 475)
            else:
                draw_text("* Вимсан смиренно приблизился.", 50, WHITE, 120, 475)
            screen.blit(load_enemies("whimsun"), (570, 250))

            if action == 1:
                pygame.draw.rect(screen, YELLOW, (60, 760, 250, 80), 6)
                pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
                pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
                pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
                draw_text("БИТВА", 56, YELLOW, 130, 768)
                draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
                draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
                draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
                screen.blit(heart_image, (83, 786))

                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            action = min(action + 1, 4)
                        elif event.key == pygame.K_a:
                            action = max(action - 1, 1)
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            menu = False
                            battle_with_whimsun = True

            if action == 2:
                pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
                pygame.draw.rect(screen, YELLOW, (445, 760, 280, 80), 6)
                pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
                pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
                draw_text("БИТВА", 56, ORANGE, 130, 768)
                draw_text("ДЕЙСТВ", 56, YELLOW, 515, 768)
                draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
                draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
                screen.blit(heart_image, (468, 786))

                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            action = min(action + 1, 4)
                        elif event.key == pygame.K_a:
                            action = max(action - 1, 1)
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            menu = False
                            whimsun_action_1 = True

            if action == 3:
                pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
                pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
                pygame.draw.rect(screen, YELLOW, (860, 760, 220, 80), 6)
                pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
                draw_text("БИТВА", 56, ORANGE, 130, 768)
                draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
                draw_text("ВЕЩИ", 56, YELLOW, 930, 768)
                draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
                screen.blit(heart_image, (883, 786))

                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            action = min(action + 1, 4)
                        elif event.key == pygame.K_a:
                            action = max(action - 1, 1)
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            menu = False
                            whimsun_things = True

            if action == 4:
                pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
                pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
                pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
                pygame.draw.rect(screen, YELLOW, (1220, 760, 280, 80), 6)
                draw_text("БИТВА", 56, ORANGE, 130, 768)
                draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
                draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
                draw_text("ПОЩАДА", 56, YELLOW, 1290, 768)
                screen.blit(heart_image, (1243, 786))

                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            action = min(action + 1, 4)
                        elif event.key == pygame.K_a:
                            action = max(action - 1, 1)
                        elif (event.key == pygame.K_RETURN or event.key == pygame.K_z):
                            menu = False
                            whimsun_mercy = True

        # Battle mode with Whimsun
        if battle_with_whimsun:
            event_result = None
            screen.blit(load_enemies("whimsun"), (570, 250))
            delta = clock.tick(60) / 1000.0

            # Update indicator pos
            if active_scale:
                indicator_pos += indicator_speed * delta

            # blinking indicator
            if blinking:
                current_time = time.time()
                if current_time - blink_start_time >= blink_duration:
                    blinking = False
                else:
                    blink_state = int((current_time - blink_start_time) * 10) % 2 == 0

            screen.blit(battle_scale, (70, 460))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            if indicator_pos >= bar_end:
                battle_with_whimsun = False
                menu = True
                indicator_pos = bar_start

            event_result = handle_events()
            if event_result is False:
                running = False
            elif event_result:
                kill.play()
                active_scale = False
                blinking = True
                blink_start_time = time.time()
                if indicator_pos < 750:
                    b = 2.0 * (indicator_pos - bar_start) / (750 - bar_start)
                elif indicator_pos > 800:
                    b = 2.0 * (bar_end - indicator_pos) / (bar_end - 800)
                else:
                    b = 2.2
                damage = 10

            if active_scale:
                pygame.draw.rect(screen, WHITE, (
                    indicator_pos - indicator_width // 2, bar_y - indicator_height // 2, indicator_width,
                    indicator_height))
            elif blinking:
                whimsun_hp -= 0.09
                if damage < 10:
                    draw_text(f"{damage}", 90, RED, 630, 120)
                elif 10 <= damage < 20:
                    draw_text(f"{damage}", 90, RED, 600, 120)
                elif damage >= 20:
                    draw_text(f"{damage}", 90, RED, 610, 120)
                draw_life_bar(screen, 580, 220, 140, 20, whimsun_hp, max_whimsun_hp)
                if blink_state:
                    pygame.draw.rect(screen, WHITE, (
                        indicator_pos - indicator_width // 2, bar_y - indicator_height // 2, indicator_width,
                        indicator_height))
                else:
                    screen.blit(damage_sprite, (640, 280))
            else:
                if whimsun_hp <= 0:
                    exp += 2
                    money += 2
                    current_lvl = calculate_lvl(exp)
                    player_hp, player_atk, player_def = calculate_stats(current_lvl)
                    battle_with_whimsun = False
                    victory = True
                else:
                    whimsun_end = time.time()
                    battle_with_whimsun = False
                    whimsun_attacking = True
                    active_scale = True
                    indicator_pos = bar_start

        # Whimsun victory
        if victory:
            if victory_start_time is None:
                victory_start_time = time.time()
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, whimsun_defeated_mes)

            if dialogue_completed:
                fade_to_music("ruins", 1000)
                score += 1
                player_counter += 1
                victory = False
                whimsun = False
                standard = True
                victory_start_time = None
                active_scale = True
                indicator_pos = bar_start
                ruins_genocide_counter += 1

            draw_text(typing_text, 50, WHITE, 120, 475)

        if whimsun_things:
            screen.blit(load_enemies("whimsun"), (570, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            if froggit_things_action == 1:
                draw_text("СТРАНИЦА 1", 50, WHITE, 1050, 620)
                if len(inventory) >= 1:
                    draw_text(f"{inventory[0]['name']}", 50, WHITE, 160, 475)
                if len(inventory) >= 2:
                    draw_text(f"{inventory[1]['name']}", 50, WHITE, 160, 535)
                if len(inventory) >= 3:
                    draw_text(f"{inventory[2]['name']}", 50, WHITE, 780, 475)
                if len(inventory) >= 4:
                    draw_text(f"{inventory[3]['name']}", 50, WHITE, 780, 535)

                if froggit_selected_thing == 1:
                    screen.blit(heart_image, (100, 490))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_s and len(inventory) >= 2:
                                froggit_selected_thing += 1
                            elif event.key == pygame.K_d and len(inventory) >= 3:
                                froggit_selected_thing += 2
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                whimsun_things = False
                                menu = True

                if froggit_selected_thing == 2:
                    screen.blit(heart_image, (100, 550))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_w:
                                froggit_selected_thing -= 1
                            elif event.key == pygame.K_d and len(inventory) >= 4:
                                froggit_selected_thing += 2
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                whimsun_things = False
                                menu = True

                if froggit_selected_thing == 3:
                    screen.blit(heart_image, (720, 490))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_a:
                                froggit_selected_thing -= 2
                            elif event.key == pygame.K_s and len(inventory) >= 4:
                                froggit_selected_thing += 1
                            elif event.key == pygame.K_d and len(inventory) >= 5:
                                froggit_selected_thing += 2
                                froggit_things_action = 2
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                whimsun_things = False
                                menu = True

                if froggit_selected_thing == 4:
                    screen.blit(heart_image, (720, 550))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_w:
                                froggit_selected_thing -= 1
                            elif event.key == pygame.K_a:
                                froggit_selected_thing -= 2
                            elif event.key == pygame.K_d and len(inventory) >= 5:
                                froggit_selected_thing += 1
                                froggit_things_action = 2
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                whimsun_things = False
                                menu = True

            if froggit_things_action == 2:
                draw_text("СТРАНИЦА 2", 50, WHITE, 1050, 620)
                if len(inventory) >= 5:
                    draw_text(f"{inventory[4]['name']}", 50, WHITE, 160, 475)
                if len(inventory) >= 6:
                    draw_text(f"{inventory[5]['name']}", 50, WHITE, 160, 535)
                if len(inventory) >= 7:
                    draw_text(f"{inventory[6]['name']}", 50, WHITE, 780, 475)
                if len(inventory) >= 8:
                    draw_text(f"{inventory[7]['name']}", 50, WHITE, 780, 535)

                if froggit_selected_thing == 5:
                    screen.blit(heart_image, (100, 490))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_s and len(inventory) >= 6:
                                froggit_selected_thing += 1
                            elif event.key == pygame.K_d and len(inventory) >= 7:
                                froggit_selected_thing += 2
                            elif event.key == pygame.K_a:
                                froggit_selected_thing -= 1
                                froggit_things_action = 1
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                whimsun_things = False
                                menu = True

                if froggit_selected_thing == 6:
                    screen.blit(heart_image, (100, 550))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_w:
                                froggit_selected_thing -= 1
                            elif event.key == pygame.K_d and len(inventory) >= 8:
                                froggit_selected_thing += 2
                            elif event.key == pygame.K_a:
                                froggit_selected_thing -= 2
                                froggit_things_action = 1
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                whimsun_things = False
                                menu = True

                if froggit_selected_thing == 7:
                    screen.blit(heart_image, (720, 490))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_a:
                                froggit_selected_thing -= 2
                            elif event.key == pygame.K_s and len(inventory) >= 8:
                                froggit_selected_thing += 1
                            elif event.key == pygame.K_d and len(inventory) >= 7:
                                froggit_selected_thing += 2
                                froggit_things_action = 2
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                whimsun_things = False
                                menu = True

                if froggit_selected_thing == 8:
                    screen.blit(heart_image, (720, 550))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_w:
                                froggit_selected_thing -= 1
                            elif event.key == pygame.K_a:
                                froggit_selected_thing -= 2
                            elif event.key == pygame.K_d and len(inventory) >= 7:
                                froggit_selected_thing += 1
                                froggit_things_action = 2
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                whimsun_things = False
                                menu = True

            if froggit_thing_used:
                delta_time = clock.tick(60) / 1000.0

                if inventory[froggit_selected_thing - 1]["type"] == "food":
                    string = [f"{inventory[0]['name']} была съедена."]
                else:
                    string = [f"{inventory[0]['name']} было экипировано."]

                dialogue_completed = update_typing_text_with_delay(delta_time, string)

                if dialogue_completed:
                    if inventory[froggit_selected_thing - 1]["type"] == "food":
                        current_hp = min(player_hp, current_hp + inventory[froggit_selected_thing - 1]["value"])
                    elif inventory[froggit_selected_thing - 1]["type"] == "weapon":
                        current_weapon = inventory[froggit_selected_thing - 1]["value"]
                    else:
                        current_armor = inventory[froggit_selected_thing - 1]["value"]
                    remove_item_from_inventory(inventory, inventory[froggit_selected_thing - 1]["name"], 1)
                    froggit_thing_used = False
                    froggit_selected_thing = 1
                    froggit_things_action = 1
                    whimsun_things = False
                    whimsun_attacking = True

                draw_text(typing_text, 50, WHITE, 120, 475)

        if whimsun_action_1:
            screen.blit(load_enemies("whimsun"), (570, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
            draw_text("* Вимсан", 50, WHITE, 160, 475)
            screen.blit(heart_image, (100, 490))
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN or event.key == pygame.K_z:
                        whimsun_action_1 = False
                        whimsun_action_2 = True
                    elif event.key == pygame.K_BACKSPACE:
                        whimsun_action_1 = False
                        menu = True

        if whimsun_action_2:
            screen.blit(load_enemies("whimsun"), (570, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
            draw_text("* Оценить", 50, WHITE, 160, 475)
            draw_text("* Комплимент", 50, WHITE, 690, 475)
            draw_text("* Угрожать", 50, WHITE, 160, 545)

            if talking_whimsun == 1:
                screen.blit(heart_image, (100, 490))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            talking_whimsun += 1
                        elif event.key == pygame.K_s:
                            talking_whimsun += 2
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            whimsun_action_2 = False
                            evaluate_whimsun = True
                        elif event.key == pygame.K_BACKSPACE:
                            whimsun_action_2 = False
                            whimsun_action_1 = True

            if talking_whimsun == 2:
                screen.blit(heart_image, (630, 490))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_a:
                            talking_whimsun -= 1
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            whimsun_action_2 = False
                            compliment_whimsun = True
                        elif event.key == pygame.K_BACKSPACE:
                            whimsun_action_2 = False
                            whimsun_action_1 = True

            if talking_whimsun == 3:
                screen.blit(heart_image, (100, 560))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_w:
                            talking_whimsun -= 2
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            whimsun_action_2 = False
                            threaten_whimsun = True
                        elif event.key == pygame.K_BACKSPACE:
                            whimsun_action_2 = False
                            whimsun_action_1 = True

        if evaluate_whimsun:
            screen.blit(load_enemies("whimsun"), (570, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, whimsun_mes_1)

            if dialogue_completed:
                froggit_end = time.time()
                evaluate_whimsun = False
                whimsun_attacking = True

            draw_text(typing_text, 50, WHITE, 120, 475)

        if compliment_whimsun:
            screen.blit(load_enemies("whimsun"), (570, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, whimsun_mes_2)

            if dialogue_completed:
                if whimsun_threaten:
                    whimsun_threaten_and_complemented = True
                else:
                    whimsun_complemented = True
                compliment_whimsun = False
                done_mercy = True

            draw_text(typing_text, 50, WHITE, 120, 475)

        if threaten_whimsun:
            screen.blit(load_enemies("whimsun"), (570, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, whimsun_mes_3)

            if dialogue_completed:
                froggit_end = time.time()
                threaten_whimsun = False
                whimsun_attacking = True
                whimsun_threaten = True

            draw_text(typing_text, 50, WHITE, 120, 475)

        if whimsun_mercy:
            screen.blit(load_enemies("whimsun"), (570, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
            draw_text("* Пощадить", 50, YELLOW, 160, 475)
            draw_text("* Сбежать", 50, WHITE, 160, 545)

            if mercy_whimsun_action == 1:
                screen.blit(heart_image, (100, 490))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_s:
                            mercy_whimsun_action += 1
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            whimsun_mercy = False
                            done_mercy = True
                        elif event.key == pygame.K_BACKSPACE:
                            whimsun_mercy = False
                            menu = True

            if mercy_whimsun_action == 2:
                screen.blit(heart_image, (100, 560))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_w:
                            mercy_whimsun_action -= 1
                        elif (event.key == pygame.K_RETURN or event.key == pygame.K_z) and get_armor_name(
                                current_armor) == "Бинт":
                            whimsun_mercy = False
                            run_away_from_whimsun = True
                            blink_start_time = time.time()
                            mercy_whimsun_action = 1
                        elif event.key == pygame.K_BACKSPACE:
                            whimsun_mercy = False
                            menu = True

        if whimsun_attacking:
            screen.blit(load_enemies("whimsun"), (570, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            # Move the soul
            if keys[pygame.K_a] and heart_pos[0] > 590:
                heart_pos[0] -= heart_speed
            if keys[pygame.K_d] and heart_pos[0] < 920:
                heart_pos[0] += heart_speed
            if keys[pygame.K_w] and heart_pos[1] > 470:
                heart_pos[1] -= heart_speed
            if keys[pygame.K_s] and heart_pos[1] < 670:
                heart_pos[1] += heart_speed

            # Draw the soul
            screen.blit(heart_image, heart_pos)

            if not attack_chosen:
                whimsun_attack = random.choice([1, 2])
                attack_chosen = True

            if whimsun_attack == 1 and wave_active:
                delta_time = clock.tick(60) / 1000.0
                dialogue_completed = update_typing_text_without_delay(delta_time, whimsun_atk_mes)
                screen.blit(dialogue_cloud, (730, 250))

                if dialogue_completed:
                    obstacles.clear()
                    whimsun_attack_1_timer = pygame.time.get_ticks()
                    whimsun_attack_1_duration = 10000
                    whimsun_attack_1_spawn_timer = pygame.time.get_ticks()
                    wave_active = False

                draw_text(typing_text, 26, BLACK, 800, 265)

            if whimsun_attack == 1 and not wave_active:
                current_time = pygame.time.get_ticks()
                elapsed_time = current_time - whimsun_attack_1_timer

                if current_time - whimsun_attack_1_spawn_timer > 500:
                    for offset in [-50, 50]:
                        obstacles.append({
                            "x": heart_pos[0] + offset,
                            "y": 700,
                            "speed": 2,
                            "state": 0,
                            "last_toggle": pygame.time.get_ticks()
                        })
                    whimsun_attack_1_spawn_timer = current_time

                # Обработка движения и состояния объектов
                for obs in obstacles[:]:
                    # Движение вверх
                    obs["y"] -= obs["speed"]

                    # Удаляем объекты, достигшие y = 400
                    if obs["y"] <= 400:
                        obstacles.remove(obs)
                        continue

                    # Смена состояния (анимация)
                    current_time = pygame.time.get_ticks()
                    if current_time - obs["last_toggle"] > 50:
                        obs["state"] = 1 - obs["state"]
                        obs["last_toggle"] = current_time

                    # Отрисовка объекта
                    if obs["state"] == 0:
                        image_to_draw = whimsun_attack_1
                    else:
                        image_to_draw = whimsun_attack_2

                    heart_rect = pygame.Rect(heart_pos[0], heart_pos[1], heart_image.get_width(),
                                             heart_image.get_height())

                    rect = image_to_draw.get_rect(center=(obs["x"], obs["y"]))
                    screen.blit(image_to_draw, rect.topleft)

                    # Проверка столкновения с сердцем
                    if rect.colliderect(heart_rect):
                        current_hp = max(0, current_hp - 5)
                        obstacles.remove(obs)
                        break

                if current_hp == 0:
                    whimsun_attacking = False
                    fade_to_music("ruins", 1000)
                    whimsun = False
                    standard = True
                    all_collide = False
                    wave_active = True
                    attack_chosen = False

                if elapsed_time >= whimsun_attack_1_duration:
                    whimsun_attacking = False
                    menu = True
                    all_collide = False
                    wave_active = True
                    attack_chosen = False
                    obstacles.clear()

            if whimsun_attack == 2 and wave_active:
                delta_time = clock.tick(60) / 1000.0
                dialogue_completed = update_typing_text_without_delay(delta_time, whimsun_atk_mes)
                screen.blit(dialogue_cloud, (730, 250))

                if dialogue_completed:
                    obstacles.clear()
                    center_x, center_y = SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 150
                    start_radius = 50
                    end_radius = 120
                    num_obstacles = 10
                    for i in range(num_obstacles):
                        angle = 2 * math.pi * i / num_obstacles
                        x = center_x + start_radius * math.cos(angle)
                        y = center_y + start_radius * math.sin(angle)
                        target_x = center_x + end_radius * math.cos(angle)
                        target_y = center_y + end_radius * math.sin(angle)
                        obstacles.append({
                            "x": x,
                            "y": y,
                            "target_x": target_x,
                            "target_y": target_y,
                            "speed": 0.4,
                            "state": 0,
                            "last_toggle": pygame.time.get_ticks()
                        })
                    wave_active = False

                draw_text(typing_text, 26, BLACK, 800, 265)

            if whimsun_attack == 2 and not wave_active:
                r_max = 120
                for obs in obstacles[:]:
                    dx = obs["target_x"] - obs["x"]
                    dy = obs["target_y"] - obs["y"]
                    dist = math.hypot(dx, dy)
                    if dist > 1:
                        obs["x"] += (dx / dist) * obs["speed"]
                        obs["y"] += (dy / dist) * obs["speed"]
                    else:
                        obstacles.clear()

                    current_time = pygame.time.get_ticks()
                    if current_time - obs["last_toggle"] > 50:
                        obs["state"] = 1 - obs["state"]
                        obs["last_toggle"] = current_time

                    if obs["state"] == 0:
                        image_to_draw = whimsun_attack_1
                    else:
                        image_to_draw = whimsun_attack_2

                    heart_rect = pygame.Rect(heart_pos[0], heart_pos[1], heart_image.get_width(),
                                             heart_image.get_height())

                    rect = image_to_draw.get_rect(center=(obs["x"], obs["y"]))
                    screen.blit(image_to_draw, rect.topleft)

                    if rect.colliderect(heart_rect):
                        current_hp = max(0, current_hp - 5)
                        obstacles.clear()

                if current_hp == 0:
                    whimsun_attacking = False
                    fade_to_music("ruins", 1000)
                    whimsun = False
                    standard = True
                    all_collide = False
                    wave_active = True
                    attack_chosen = False

                if len(obstacles) == 0:
                    whimsun_attacking = False
                    menu = True
                    all_collide = False
                    wave_active = True
                    attack_chosen = False
                    obstacles.clear()

        if done_mercy:
            screen.blit(load_enemies("whimsun"), (570, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            if whimsun_threaten_and_complemented:
                dialogue_completed = update_typing_text_with_delay(delta_time, whimsun_mercy_mes_threaten)
            elif whimsun_complemented:
                dialogue_completed = update_typing_text_with_delay(delta_time, whimsun_mercy_mes_complemented)
            else:
                dialogue_completed = update_typing_text_with_delay(delta_time, whimsun_mercy_mes_main)

            if dialogue_completed:
                if whimsun_threaten_and_complemented:
                    money += 2
                done_mercy = False
                whimsun = False
                standard = True
                fade_to_music("ruins", 1000)
                ruins_pacifist_counter += 1

            draw_text(typing_text, 50, WHITE, 120, 475)

        if run_away_from_whimsun:
            screen.blit(load_enemies("whimsun"), (570, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
            draw_text("* Удалось сбежать...", 50, WHITE, 160, 475)
            current_time = time.time()
            blink_state = int((current_time - blink_start_time) * 4) % 2 == 0

            if blink_state:
                screen.blit(soul_run_1, (soul_run_start_pos_x, soul_run_start_pos_y))
            else:
                screen.blit(soul_run_2, (soul_run_start_pos_x, soul_run_start_pos_y))

            if soul_run_start_pos_x > -50:
                soul_run_start_pos_x -= 1
            else:
                run_away_from_whimsun = False
                whimsun = False
                fade_to_music("ruins", 1000)
                standard = True
                soul_run_start_pos_x = 100

    # Battle with Moldsmal
    if moldsmal:
        # Быстрая обработка событий
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        fade_to_music("anticipation", 1000)
        screen.fill(BLACK)
        if moldsmal_attacking:
            pygame.draw.rect(screen, WHITE, (580, 460, 380, 250), 8)
        else:
            pygame.draw.rect(screen, WHITE, (60, 450, 1440, 255), 10)
        pygame.draw.rect(screen, DARK_GREEN, (20, 20, 1500, 420), 2)
        pygame.draw.rect(screen, DARK_GREEN, (270, 20, 250, 420), 2)
        pygame.draw.rect(screen, DARK_GREEN, (520, 20, 250, 420), 2)
        pygame.draw.rect(screen, DARK_GREEN, (1020, 20, 250, 420), 2)
        pygame.draw.rect(screen, DARK_GREEN, (20, 230, 1500, 210), 2)
        draw_text(name, 35, WHITE, 50, 710)
        draw_text(f"lvl {current_lvl}", 35, WHITE, 330, 710)
        draw_text("HP", 35, WHITE, 600, 710)
        draw_life_bar(screen, 660, 715, 50, 30, current_hp, player_hp)
        if current_hp >= 10:
            draw_text(f"{current_hp} / {player_hp}", 35, WHITE, 735, 710)
        if current_hp < 10:
            draw_text(f"0{current_hp} / {player_hp}", 35, WHITE, 735, 710)

        # Main menu with moldsmal
        if menu:
            draw_text("* Минижелл встал на пути!", 50, WHITE, 120, 475)
            screen.blit(load_enemies("moldsmal"), (550, 250))
            if is_migosp:
                screen.blit(load_enemies("migosp"), (850, 250))

            if action == 1:
                pygame.draw.rect(screen, YELLOW, (60, 760, 250, 80), 6)
                pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
                pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
                pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
                draw_text("БИТВА", 56, YELLOW, 130, 768)
                draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
                draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
                draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
                screen.blit(heart_image, (83, 786))

                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            action = min(action + 1, 4)
                        elif event.key == pygame.K_a:
                            action = max(action - 1, 1)
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            menu = False
                            if is_migosp:
                                check_battle = True
                            else:
                                battle_with_moldsmal = True

            if action == 2:
                pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
                pygame.draw.rect(screen, YELLOW, (445, 760, 280, 80), 6)
                pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
                pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
                draw_text("БИТВА", 56, ORANGE, 130, 768)
                draw_text("ДЕЙСТВ", 56, YELLOW, 515, 768)
                draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
                draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
                screen.blit(heart_image, (468, 786))

                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            action = min(action + 1, 4)
                        elif event.key == pygame.K_a:
                            action = max(action - 1, 1)
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            menu = False
                            moldsmal_action_1 = True

            if action == 3:
                pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
                pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
                pygame.draw.rect(screen, YELLOW, (860, 760, 220, 80), 6)
                pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
                draw_text("БИТВА", 56, ORANGE, 130, 768)
                draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
                draw_text("ВЕЩИ", 56, YELLOW, 930, 768)
                draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
                screen.blit(heart_image, (883, 786))

                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            action = min(action + 1, 4)
                        elif event.key == pygame.K_a:
                            action = max(action - 1, 1)
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            menu = False
                            moldsmal_things = True

            if action == 4:
                pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
                pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
                pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
                pygame.draw.rect(screen, YELLOW, (1220, 760, 280, 80), 6)
                draw_text("БИТВА", 56, ORANGE, 130, 768)
                draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
                draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
                draw_text("ПОЩАДА", 56, YELLOW, 1290, 768)
                screen.blit(heart_image, (1243, 786))

                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            action = min(action + 1, 4)
                        elif event.key == pygame.K_a:
                            action = max(action - 1, 1)
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            menu = False
                            moldsmal_mercy = True

        if check_battle:
            screen.blit(load_enemies("moldsmal"), (550, 250))
            screen.blit(load_enemies("migosp"), (850, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
            draw_text("* Минишелл", 50, WHITE, 160, 475)
            draw_text("* Мигосп", 50, WHITE, 160, 545)

            if battle_choosen == 1:
                    screen.blit(heart_image, (100, 490))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_s:
                                battle_choosen += 1
                            elif (event.key == pygame.K_RETURN or event.key == pygame.K_z) and vegetoid_hp > 0:
                                check_battle = False
                                battle_with_moldsmal = True

            if battle_choosen == 2:
                screen.blit(heart_image, (100, 560))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_w:
                            battle_choosen -= 1
                        elif (event.key == pygame.K_RETURN or event.key == pygame.K_z) and migosp_hp > 0:
                            check_battle = False
                            battle_with_migosp = True
                            battle_choosen = 1

        # Battle mode with moldsmal
        if battle_with_moldsmal:
            event_result = None
            screen.blit(load_enemies("moldsmal"), (550, 250))
            delta = clock.tick(60) / 1000.0

            # Update indicator pos
            if active_scale:
                indicator_pos += indicator_speed * delta

            # blinking indicator
            if blinking:
                current_time = time.time()
                if current_time - blink_start_time >= blink_duration:
                    blinking = False
                else:
                    blink_state = int((current_time - blink_start_time) * 10) % 2 == 0

            screen.blit(battle_scale, (70, 460))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            if indicator_pos >= bar_end:
                battle_with_moldsmal = False
                menu = True
                indicator_pos = bar_start

            event_result = handle_events()
            if event_result is False:
                running = False
            elif event_result:
                kill.play()
                active_scale = False
                blinking = True
                blink_start_time = time.time()
                if indicator_pos < 750:
                    b = 2.0 * (indicator_pos - bar_start) / (750 - bar_start)
                elif indicator_pos > 800:
                    b = 2.0 * (bar_end - indicator_pos) / (bar_end - 800)
                else:
                    b = 2.2
                damage = calculate_damage(current_weapon, player_atk, moldsmal_def, b)

            if active_scale:
                pygame.draw.rect(screen, WHITE, (
                    indicator_pos - indicator_width // 2, bar_y - indicator_height // 2, indicator_width,
                    indicator_height))
            elif blinking:
                moldsmal_hp -= b * 0.0818
                if damage < 10:
                    draw_text(f"{damage}", 90, RED, 630, 120)
                elif 10 <= damage < 20:
                    draw_text(f"{damage}", 90, RED, 600, 120)
                elif damage >= 20:
                    draw_text(f"{damage}", 90, RED, 610, 120)
                draw_life_bar(screen, 580, 220, 140, 20, moldsmal_hp, max_moldsmal_hp)
                if blink_state:
                    pygame.draw.rect(screen, WHITE, (
                        indicator_pos - indicator_width // 2, bar_y - indicator_height // 2, indicator_width,
                        indicator_height))
                else:
                    screen.blit(damage_sprite, (640, 280))
            else:
                if moldsmal_hp <= 0:
                    exp += 3
                    money += 3
                    current_lvl = calculate_lvl(exp)
                    player_hp, player_atk, player_def = calculate_stats(current_lvl)
                    battle_with_moldsmal = False
                    victory = True
                else:
                    moldsmal_end = time.time()
                    battle_with_moldsmal = False
                    moldsmal_attacking = True
                    active_scale = True
                    indicator_pos = bar_start

        if battle_with_migosp:
            event_result = None
            screen.blit(load_enemies("moldsmal"), (550, 250))
            screen.blit(load_enemies("migosp"), (850, 250))
            delta = clock.tick(60) / 1000.0

            # Update indicator pos
            if active_scale:
                indicator_pos += indicator_speed * delta

            # blinking indicator
            if blinking:
                current_time = time.time()
                if current_time - blink_start_time >= blink_duration:
                    blinking = False
                else:
                    blink_state = int((current_time - blink_start_time) * 10) % 2 == 0

            screen.blit(battle_scale, (70, 460))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            if indicator_pos >= bar_end:
                battle_with_migosp = False
                menu = True
                indicator_pos = bar_start

            event_result = handle_events()
            if event_result is False:
                running = False
            elif event_result:
                kill.play()
                active_scale = False
                blinking = True
                blink_start_time = time.time()
                if indicator_pos < 750:
                    b = 2.0 * (indicator_pos - bar_start) / (750 - bar_start)
                elif indicator_pos > 800:
                    b = 2.0 * (bar_end - indicator_pos) / (bar_end - 800)
                else:
                    b = 2.2
                damage = calculate_damage(current_weapon, player_atk, migosp_def, b)

            if active_scale:
                pygame.draw.rect(screen, WHITE, (
                    indicator_pos - indicator_width // 2, bar_y - indicator_height // 2, indicator_width,
                    indicator_height))
            elif blinking:
                migosp_hp -= b * 0.084
                if damage < 10:
                    draw_text(f"{damage}", 90, RED, 890, 60)
                elif 10 <= damage < 20:
                    draw_text(f"{damage}", 90, RED, 850, 60)
                elif damage >= 20:
                    draw_text(f"{damage}", 90, RED, 860, 60)
                draw_life_bar(screen, 840, 160, 140, 20, migosp_hp, max_migosp_hp)
                if blink_state:
                    pygame.draw.rect(screen, WHITE, (
                        indicator_pos - indicator_width // 2, bar_y - indicator_height // 2, indicator_width,
                        indicator_height))
                else:
                    screen.blit(damage_sprite, (900, 280))
            else:
                if moldsmal_hp <= 0 and migosp_hp <= 0:
                    exp += 6
                    exp += 5
                    money += 1
                    money += 2
                    current_lvl = calculate_lvl(exp)
                    player_hp, player_atk, player_def = calculate_stats(current_lvl)
                    battle_with_migosp = False
                    victory = True
                    typing_text = ""
                else:
                    moldsmal_end = time.time()
                    battle_with_migosp = False
                    moldsmal_attacking = True
                    active_scale = True
                    indicator_pos = bar_start

        # moldsmal victory
        if victory:
            if victory_start_time is None:
                victory_start_time = time.time()
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, moldsmal_defeated_mes)

            if dialogue_completed:
                fade_to_music("ruins", 1000)
                score += 1
                player_counter += 1
                victory = False
                moldsmal = False
                standard = True
                victory_start_time = None
                active_scale = True
                indicator_pos = bar_start
                ruins_genocide_counter += 1

            draw_text(typing_text, 50, WHITE, 120, 475)

        if moldsmal_things:
            screen.blit(load_enemies("moldsmal"), (550, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            if froggit_things_action == 1:
                draw_text("СТРАНИЦА 1", 50, WHITE, 1050, 620)
                if len(inventory) >= 1:
                    draw_text(f"{inventory[0]['name']}", 50, WHITE, 160, 475)
                if len(inventory) >= 2:
                    draw_text(f"{inventory[1]['name']}", 50, WHITE, 160, 535)
                if len(inventory) >= 3:
                    draw_text(f"{inventory[2]['name']}", 50, WHITE, 780, 475)
                if len(inventory) >= 4:
                    draw_text(f"{inventory[3]['name']}", 50, WHITE, 780, 535)

                if froggit_selected_thing == 1:
                    screen.blit(heart_image, (100, 490))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_s and len(inventory) >= 2:
                                froggit_selected_thing += 1
                            elif event.key == pygame.K_d and len(inventory) >= 3:
                                froggit_selected_thing += 2
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                moldsmal_things = False
                                menu = True

                if froggit_selected_thing == 2:
                    screen.blit(heart_image, (100, 550))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_w:
                                froggit_selected_thing -= 1
                            elif event.key == pygame.K_d and len(inventory) >= 4:
                                froggit_selected_thing += 2
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                moldsmal_things = False
                                menu = True

                if froggit_selected_thing == 3:
                    screen.blit(heart_image, (720, 490))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_a:
                                froggit_selected_thing -= 2
                            elif event.key == pygame.K_s and len(inventory) >= 4:
                                froggit_selected_thing += 1
                            elif event.key == pygame.K_d and len(inventory) >= 5:
                                froggit_selected_thing += 2
                                froggit_things_action = 2
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                moldsmal_things = False
                                menu = True

                if froggit_selected_thing == 4:
                    screen.blit(heart_image, (720, 550))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_w:
                                froggit_selected_thing -= 1
                            elif event.key == pygame.K_a:
                                froggit_selected_thing -= 2
                            elif event.key == pygame.K_d and len(inventory) >= 5:
                                froggit_selected_thing += 1
                                froggit_things_action = 2
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                moldsmal_things = False
                                menu = True

            if froggit_things_action == 2:
                draw_text("СТРАНИЦА 2", 50, WHITE, 1050, 620)
                if len(inventory) >= 5:
                    draw_text(f"{inventory[4]['name']}", 50, WHITE, 160, 475)
                if len(inventory) >= 6:
                    draw_text(f"{inventory[5]['name']}", 50, WHITE, 160, 535)
                if len(inventory) >= 7:
                    draw_text(f"{inventory[6]['name']}", 50, WHITE, 780, 475)
                if len(inventory) >= 8:
                    draw_text(f"{inventory[7]['name']}", 50, WHITE, 780, 535)

                if froggit_selected_thing == 5:
                    screen.blit(heart_image, (100, 490))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_s and len(inventory) >= 6:
                                froggit_selected_thing += 1
                            elif event.key == pygame.K_d and len(inventory) >= 7:
                                froggit_selected_thing += 2
                            elif event.key == pygame.K_a:
                                froggit_selected_thing -= 1
                                froggit_things_action = 1
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                moldsmal_things = False
                                menu = True

                if froggit_selected_thing == 6:
                    screen.blit(heart_image, (100, 550))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_w:
                                froggit_selected_thing -= 1
                            elif event.key == pygame.K_d and len(inventory) >= 8:
                                froggit_selected_thing += 2
                            elif event.key == pygame.K_a:
                                froggit_selected_thing -= 2
                                froggit_things_action = 1
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                moldsmal_things = False
                                menu = True

                if froggit_selected_thing == 7:
                    screen.blit(heart_image, (720, 490))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_a:
                                froggit_selected_thing -= 2
                            elif event.key == pygame.K_s and len(inventory) >= 8:
                                froggit_selected_thing += 1
                            elif event.key == pygame.K_d and len(inventory) >= 7:
                                froggit_selected_thing += 2
                                froggit_things_action = 2
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                moldsmal_things = False
                                menu = True

                if froggit_selected_thing == 8:
                    screen.blit(heart_image, (720, 550))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_w:
                                froggit_selected_thing -= 1
                            elif event.key == pygame.K_a:
                                froggit_selected_thing -= 2
                            elif event.key == pygame.K_d and len(inventory) >= 7:
                                froggit_selected_thing += 1
                                froggit_things_action = 2
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                moldsmal_things = False
                                menu = True

            if froggit_thing_used:
                delta_time = clock.tick(60) / 1000.0

                if inventory[froggit_selected_thing - 1]["type"] == "food":
                    string = [f"{inventory[0]['name']} была съедена."]
                else:
                    string = [f"{inventory[0]['name']} было экипировано."]

                dialogue_completed = update_typing_text_with_delay(delta_time, string)

                if dialogue_completed:
                    if inventory[froggit_selected_thing - 1]["type"] == "food":
                        current_hp = min(player_hp, current_hp + inventory[froggit_selected_thing - 1]["value"])
                    elif inventory[froggit_selected_thing - 1]["type"] == "weapon":
                        current_weapon = inventory[froggit_selected_thing - 1]["value"]
                    else:
                        current_armor = inventory[froggit_selected_thing - 1]["value"]
                    remove_item_from_inventory(inventory, inventory[froggit_selected_thing - 1]["name"], 1)
                    froggit_thing_used = False
                    froggit_selected_thing = 1
                    froggit_things_action = 1
                    moldsmal_things = False
                    moldsmal_attacking = True

                draw_text(typing_text, 50, WHITE, 120, 475)

        if moldsmal_action_1:
            screen.blit(load_enemies("moldsmal"), (550, 250))
            if is_migosp:
                screen.blit(load_enemies("migosp"), (850, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
            draw_text("* Минижелл", 50, WHITE, 160, 475)
            if is_migosp:
                draw_text("* Мигосп", 50, WHITE, 160, 545)
            
            if not is_migosp:
                screen.blit(heart_image, (100, 490))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            moldsmal_action_1 = False
                            moldsmal_action_2 = True
                        elif event.key == pygame.K_BACKSPACE:
                            moldsmal_action_1 = False
                            menu = True
            else:
                if talking_migosp == 1:
                    screen.blit(heart_image, (100, 490))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_s:
                                talking_migosp += 1
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                moldsmal_action_1 = False
                                moldsmal_action_2 = True
                            elif event.key == pygame.K_BACKSPACE:
                                moldsmal_action_1 = False
                                menu = True

                if talking_migosp == 2:
                    screen.blit(heart_image, (100, 560))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_w:
                                talking_migosp -= 1
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                moldsmal_action_1 = False
                                migosp_action = True
                                talking_migosp = 1
                            elif event.key == pygame.K_BACKSPACE:
                                moldsmal_action_1 = False
                                menu = True
                                talking_migosp = 1

        if moldsmal_action_2:
            screen.blit(load_enemies("moldsmal"), (550, 250))
            if is_migosp:
                screen.blit(load_enemies("migosp"), (850, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
            draw_text("* Оценить", 50, WHITE, 160, 475)
            draw_text("* Подражать", 50, WHITE, 690, 475)
            draw_text("* Флиртовать", 50, WHITE, 160, 545)

            if talking_moldsmal == 1:
                screen.blit(heart_image, (100, 490))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            talking_moldsmal += 1
                        elif event.key == pygame.K_s:
                            talking_moldsmal += 2
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            moldsmal_action_2 = False
                            evaluate_moldsmal = True
                        elif event.key == pygame.K_BACKSPACE:
                            moldsmal_action_2 = False
                            moldsmal_action_1 = True

            if talking_moldsmal == 2:
                screen.blit(heart_image, (630, 490))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_a:
                            talking_moldsmal -= 1
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            moldsmal_action_2 = False
                            compliment_moldsmal = True
                        elif event.key == pygame.K_BACKSPACE:
                            moldsmal_action_2 = False
                            moldsmal_action_1 = True

            if talking_moldsmal == 3:
                screen.blit(heart_image, (100, 560))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_w:
                            talking_moldsmal -= 2
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            moldsmal_action_2 = False
                            threaten_moldsmal = True
                        elif event.key == pygame.K_BACKSPACE:
                            moldsmal_action_2 = False
                            moldsmal_action_1 = True

        if migosp_action:
            screen.blit(load_enemies("moldsmal"), (550, 250))
            if is_migosp:
                screen.blit(load_enemies("migosp"), (850, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
            draw_text("* Проверить", 50, WHITE, 160, 475)
            draw_text("* Говорить", 50, WHITE, 690, 475)

            if talking_moldsmal == 1:
                screen.blit(heart_image, (100, 490))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            talking_moldsmal += 1
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            migosp_action = False
                            check_migosp = True
                        elif event.key == pygame.K_BACKSPACE:
                            migosp_action = False
                            moldsmal_action_1 = True

            if talking_moldsmal == 2:
                screen.blit(heart_image, (630, 490))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_a:
                            talking_moldsmal -= 1
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            migosp_action = False
                            talk_migosp = True
                        elif event.key == pygame.K_BACKSPACE:
                            migosp_action = False
                            moldsmal_action_1 = True

        if evaluate_moldsmal:
            screen.blit(load_enemies("moldsmal"), (550, 250))
            if is_migosp:
                screen.blit(load_enemies("migosp"), (850, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, moldsmal_mes_1)

            if dialogue_completed:
                froggit_end = time.time()
                evaluate_moldsmal = False
                moldsmal_attacking = True

            draw_text(typing_text, 50, WHITE, 120, 475)

        if compliment_moldsmal:
            screen.blit(load_enemies("moldsmal"), (550, 250))
            if is_migosp:
                screen.blit(load_enemies("migosp"), (850, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, moldsmal_mes_2)

            if dialogue_completed:
                moldsmal_complemented = True
                compliment_moldsmal = False
                moldsmal_attacking = True

            draw_text(typing_text, 50, WHITE, 120, 475)

        if threaten_moldsmal:
            screen.blit(load_enemies("moldsmal"), (550, 250))
            if is_migosp:
                screen.blit(load_enemies("migosp"), (850, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, moldsmal_mes_3)

            if dialogue_completed:
                froggit_end = time.time()
                threaten_moldsmal = False
                moldsmal_attacking = True

            draw_text(typing_text, 50, WHITE, 120, 475)

        if talk_migosp:
            screen.blit(load_enemies("moldsmal"), (550, 250))
            if is_migosp:
                screen.blit(load_enemies("migosp"), (850, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, ["МНЕ ВСЁ РАВНО."])

            if dialogue_completed:
                talk_migosp = False
                moldsmal_attacking = True

            draw_text(typing_text, 50, WHITE, 120, 475)

        if check_migosp:
            screen.blit(load_enemies("moldsmal"), (550, 250))
            if is_migosp:
                screen.blit(load_enemies("migosp"), (850, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, migosp_mes_check)

            if dialogue_completed:
                check_migosp = False
                moldsmal_attacking = True

            draw_text(typing_text, 50, WHITE, 120, 475)

        if moldsmal_mercy:
            screen.blit(load_enemies("moldsmal"), (550, 250))
            if is_migosp:
                screen.blit(load_enemies("migosp"), (850, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
            draw_text("* Пощадить", 50, YELLOW, 160, 475)
            draw_text("* Сбежать", 50, WHITE, 160, 545)

            if mercy_moldsmal_action == 1:
                screen.blit(heart_image, (100, 490))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_s:
                            mercy_moldsmal_action += 1
                        elif (event.key == pygame.K_RETURN or event.key == pygame.K_z) and (migosp_attack == 2 or not is_migosp):
                            moldsmal_mercy = False
                            done_mercy = True
                        elif event.key == pygame.K_BACKSPACE:
                            moldsmal_mercy = False
                            menu = True

            if mercy_moldsmal_action == 2:
                screen.blit(heart_image, (100, 560))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_w:
                            mercy_moldsmal_action -= 1
                        elif (event.key == pygame.K_RETURN or event.key == pygame.K_z) and get_armor_name(
                                current_armor) == "Бинт":
                            moldsmal_mercy = False
                            run_away_from_moldsmal = True
                            blink_start_time = time.time()
                            mercy_moldsmal_action = 1
                        elif event.key == pygame.K_BACKSPACE:
                            moldsmal_mercy = False
                            menu = True

        if moldsmal_attacking:
            screen.blit(load_enemies("moldsmal"), (550, 250))
            if is_migosp:
                screen.blit(load_enemies("migosp"), (850, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            # Move the soul
            if keys[pygame.K_a] and heart_pos[0] > 590:
                heart_pos[0] -= heart_speed
            if keys[pygame.K_d] and heart_pos[0] < 920:
                heart_pos[0] += heart_speed
            if keys[pygame.K_w] and heart_pos[1] > 470:
                heart_pos[1] -= heart_speed
            if keys[pygame.K_s] and heart_pos[1] < 670:
                heart_pos[1] += heart_speed

            # Draw the soul
            screen.blit(heart_image, heart_pos)

            if not attack_chosen:
                moldsmal_attack = random.choice([1, 2])
                if is_migosp:
                    if vegetoid_hp <= 0:
                        migosp_attack = 2
                    else:
                        migosp_attack = 1
                else:
                    migosp_attack = 0
                attack_chosen = True

            migosp_block_up = False
            migosp_block_down = False
            migosp_block_left = False
            migosp_block_right = False

            if migosp_attack == 1 and moldsmal_attacking:
                current_time = pygame.time.get_ticks()
                
                if current_time - migosp_sprite_timer > 200:
                    migosp_current_sprite_index = 1 - migosp_current_sprite_index
                    migosp_sprite_timer = current_time
                
                if not migosp_attack_active:
                    migosp_attack_active = True
                    migosp_attack_timer = current_time
                    migosp_barriers.clear()
                    migosp_attack_spawn_timer = current_time
                    
                    for _ in range(random.randint(3, 5)):
                        if moldsmal_attack == 1:
                            barrier_x = random.randint(590, 920)
                        else:
                            barrier_x = random.randint(655, 855)
                        barrier_y = random.randint(300, 600)
                        migosp_barriers.append({
                            "x": barrier_x,
                            "y": barrier_y,
                            "speed_x": random.uniform(-4.0, 4.0),
                            "speed_y": random.uniform(-4.0, 4.0),
                        })
                
                if migosp_attack_active:
                    elapsed_time = current_time - migosp_attack_timer
                    
                    if current_time - migosp_attack_spawn_timer > migosp_attack_intensity:
                        if moldsmal_attack == 1:
                            min_x, max_x = 590, 920
                        else:
                            min_x, max_x = 655, 855
                        min_y, max_y = 300, 600
                        
                        for barrier in migosp_barriers:
                            barrier["x"] += barrier["speed_x"]
                            barrier["y"] += barrier["speed_y"]
                            
                            if barrier["x"] < min_x:
                                barrier["x"] = min_x
                                barrier["speed_x"] = abs(barrier["speed_x"])
                            elif barrier["x"] > max_x:
                                barrier["x"] = max_x
                                barrier["speed_x"] = -abs(barrier["speed_x"])
                            
                            if barrier["y"] < min_y:
                                barrier["y"] = min_y
                                barrier["speed_y"] = abs(barrier["speed_y"])
                            elif barrier["y"] > max_y:
                                barrier["y"] = max_y
                                barrier["speed_y"] = -abs(barrier["speed_y"])
                        
                        if len(migosp_barriers) < 8 and random.random() < 0.3:
                            migosp_barriers.append({
                                "x": random.randint(min_x, max_x),
                                "y": random.randint(min_y, max_y),
                                "speed_x": random.uniform(-2.0, 2.0),
                                "speed_y": random.uniform(-2.0, 2.0),
                            })
                        
                        migosp_attack_spawn_timer = current_time
                    
                    if migosp_current_sprite_index == 0:
                        migosp_sprite = migosp_atk_1
                    else:
                        migosp_sprite = migosp_atk_2
                    
                    for barrier in migosp_barriers:
                        rect = migosp_sprite.get_rect(center=(barrier["x"], barrier["y"]))
                        screen.blit(migosp_sprite, rect.topleft)
                        
                        barrier_zone = rect.inflate(40, 40)
                        heart_rect = pygame.Rect(heart_pos[0], heart_pos[1],
                                                heart_image.get_width(), heart_image.get_height())
                        
                        if barrier_zone.colliderect(heart_rect):
                            dx = barrier["x"] - heart_pos[0]
                            dy = barrier["y"] - heart_pos[1]
                            
                            if abs(dx) > abs(dy):
                                if dx < 0:
                                    migosp_block_right = True
                                else:
                                    migosp_block_left = True
                            else:
                                if dy < 0:
                                    migosp_block_down = True
                                else:
                                    migosp_block_up = True
                    
                    if elapsed_time >= migosp_attack_duration:
                        migosp_attack_active = False
                        migosp_barriers.clear()
                        migosp_attack = 0

            if migosp_attack == 2 and moldsmal_attacking:
                current_time = pygame.time.get_ticks()
                
                if current_time - migosp_sprite_timer > 200:
                    migosp_current_sprite_index = 1 - migosp_current_sprite_index
                    migosp_sprite_timer = current_time
                
                if not migosp_attack_active:
                    migosp_attack_active = True
                    migosp_attack_timer = current_time
                    migosp_barriers.clear()
                    
                    static_positions = [
                        (760, 670)
                    ]
                    
                    selected_positions = random.sample(static_positions, min(random.randint(3, 5), len(static_positions)))
                    
                    for pos in selected_positions:
                        migosp_barriers.append({
                            "x": pos[0],
                            "y": pos[1],
                            "is_static": True,
                            "last_damage_time": 0,
                        })
                
                if migosp_attack_active:
                    elapsed_time = current_time - migosp_attack_timer
                    
                    if migosp_current_sprite_index == 0:
                        migosp_sprite = dancing_migosp_1
                    else:
                        migosp_sprite = dancing_migosp_2
                    
                    for barrier in migosp_barriers:
                        rect = migosp_sprite.get_rect(center=(barrier["x"], barrier["y"]))
                        screen.blit(migosp_sprite, rect.topleft)
                        
                        heart_rect = pygame.Rect(heart_pos[0], heart_pos[1],
                                                heart_image.get_width(), heart_image.get_height())
                        
                        if rect.colliderect(heart_rect):
                            if current_time - barrier.get("last_damage_time", 0) > 500:
                                current_hp = max(0, current_hp - 5)
                                barrier["last_damage_time"] = current_time
                                
                                if current_hp == 0:
                                    moldsmal_attacking = False
                                    fade_to_music("ruins", 1000)
                                    moldsmal = False
                                    standard = True
                                    all_collide = False
                                    wave_active = True
                                    attack_chosen = False
                                    migosp_attack_active = False
                                    migosp_barriers.clear()
                                    break
                    
                    if elapsed_time >= migosp_attack_duration:
                        vegetoid_attacking = False
                        menu = True
                        all_collide = False
                        wave_active = True
                        attack_chosen = False
                        action = 1
                        obstacles.clear()

            if moldsmal_attack == 1 and wave_active:
                delta_time = clock.tick(60) / 1000.0
                dialogue_completed = update_typing_text_without_delay(delta_time, moldsmal_atk_mes)
                screen.blit(dialogue_cloud, (730, 250))

                if dialogue_completed:
                    obstacles.clear()
                    moldsmal_attack_1_timer = pygame.time.get_ticks()
                    moldsmal_attack_1_duration = 12000
                    moldsmal_attack_1_spawn_timer = pygame.time.get_ticks()
                    wave_active = False

                draw_text(typing_text, 26, BLACK, 800, 265)

            if moldsmal_attack == 1 and not wave_active:
                current_time = pygame.time.get_ticks()
                elapsed_time = current_time - moldsmal_attack_1_timer

                # Спавн одного шара раз в 0.5 секунды в случайной позиции X (590-920)
                if current_time - moldsmal_attack_1_spawn_timer > 1200:
                    start_x = random.randint(590, 920)  # Случайная позиция по X

                    # Выбираем случайное начальное направление для зигзага
                    initial_direction = random.choice([-1, 1])

                    obstacles.append({
                        "x": start_x,
                        "y": 300,  # Начинаем сверху за пределами экрана
                        "speed_y": random.uniform(2.5, 3.5),  # Случайная вертикальная скорость
                        "speed_x": random.uniform(4, 6),  # Увеличиваем горизонтальную скорость для резких зигзагов
                        "direction_x": initial_direction,  # Начальное направление зигзага
                        "zigzag_counter": 0,  # Счетчик для контроля зигзагов
                        "zigzag_frequency": random.randint(40, 60),  # Частота смены направления (в кадрах)
                        "amplitude": random.uniform(80, 120),  # Большая амплитуда для размашистых зигзагов
                        "state": 0,
                        "last_toggle": current_time,
                        "zigzag_phase": random.uniform(0, math.pi * 2)  # Случайная начальная фаза для разнообразия
                    })
                    moldsmal_attack_1_spawn_timer = current_time

                # Обработка движения и состояния объектов
                for obs in obstacles[:]:
                    # Вертикальное движение вниз
                    obs["y"] += obs["speed_y"]

                    # Резкие размашистые зигзаги
                    obs["zigzag_counter"] += 1

                    # Вариант 1: Прямоугольный зигзаг (резкие повороты)
                    if obs["zigzag_counter"] % obs["zigzag_frequency"] < obs["zigzag_frequency"] // 2:
                        obs["x"] += obs["speed_x"] * obs["direction_x"]
                    else:
                        obs["x"] -= obs["speed_x"] * obs["direction_x"]

                    # Ограничение движения в пределах разумных границ
                    if obs["x"] < 100:
                        obs["x"] = 100
                        obs["direction_x"] *= -1  # Отскок от левой границы
                    elif obs["x"] > SCREEN_WIDTH - 100:
                        obs["x"] = SCREEN_WIDTH - 100
                        obs["direction_x"] *= -1  # Отскок от правой границы

                    # Удаляем объекты, ушедшие за нижнюю границу экрана
                    if obs["y"] >= SCREEN_HEIGHT + 100:
                        obstacles.remove(obs)
                        continue

                    # Смена состояния (анимация)
                    current_time_check = pygame.time.get_ticks()
                    if current_time_check - obs["last_toggle"] > 50:
                        obs["state"] = 1 - obs["state"]
                        obs["last_toggle"] = current_time_check

                    # Отрисовка объекта
                    if obs["state"] == 0:
                        image_to_draw = moldsmal_attack_1
                    else:
                        image_to_draw = moldsmal_attack_1

                    heart_rect = pygame.Rect(heart_pos[0], heart_pos[1], heart_image.get_width(),
                                             heart_image.get_height())

                    rect = image_to_draw.get_rect(center=(obs["x"], obs["y"]))
                    screen.blit(image_to_draw, rect.topleft)

                    # Проверка столкновения с сердцем
                    if rect.colliderect(heart_rect):
                        current_hp = max(0, current_hp - moldsmal_atk)
                        obstacles.remove(obs)
                        continue

                if current_hp == 0:
                    moldsmal_attacking = False
                    fade_to_music("ruins", 1000)
                    moldsmal = False
                    standard = True
                    all_collide = False
                    wave_active = True
                    attack_chosen = False

                if elapsed_time >= moldsmal_attack_1_duration:
                    moldsmal_attacking = False
                    menu = True
                    all_collide = False
                    wave_active = True
                    attack_chosen = False
                    obstacles.clear()

            if moldsmal_attack == 2 and wave_active:
                delta_time = clock.tick(60) / 1000.0
                dialogue_completed = update_typing_text_without_delay(delta_time, moldsmal_atk_mes)
                screen.blit(dialogue_cloud, (730, 250))

                if dialogue_completed:
                    obstacles.clear()
                    moldsmal_attack_2_timer = pygame.time.get_ticks()
                    moldsmal_attack_2_duration = 12000
                    moldsmal_attack_2_spawn_timer = pygame.time.get_ticks()
                    wave_active = False

                draw_text(typing_text, 26, BLACK, 800, 265)

            if moldsmal_attack == 2 and not wave_active:
                current_time = pygame.time.get_ticks()
                elapsed_time = current_time - moldsmal_attack_2_timer

                # Спавн одной атаки раз в 0.8 секунды в случайной позиции X (590-920)
                if current_time - moldsmal_attack_2_spawn_timer > 1200:
                    start_x = random.randint(590, 920)  # Случайная позиция по X

                    # Случайная Y-координата для взрыва в круговую атаку
                    explosion_y = random.randint(470, 670)

                    obstacles.append({
                        "type": "falling",  # Тип объекта: падающий шар
                        "x": start_x,
                        "y": 300,  # Начинаем сверху за пределами экрана
                        "speed_y": random.uniform(2.0, 3.0),  # Вертикальная скорость
                        "explosion_y": explosion_y,  # Y-координата, где произойдет взрыв
                        "has_exploded": False,  # Флаг, произошел ли уже взрыв
                        "state": 0,
                        "last_toggle": current_time,
                        "image_type": 1  # Используем moldsmal_attack_1
                    })
                    moldsmal_attack_2_spawn_timer = current_time

                # Обработка движения и состояния объектов
                for obs in obstacles[:]:
                    # Анимация смены состояния
                    current_time_check = pygame.time.get_ticks()
                    if current_time_check - obs["last_toggle"] > 50:
                        obs["state"] = 1 - obs["state"]
                        obs["last_toggle"] = current_time_check

                    # Определяем какое изображение использовать
                    if obs["type"] == "falling":
                        # Падающий шар (moldsmal_attack_1)
                        if obs["state"] == 0:
                            image_to_draw = moldsmal_attack_1
                        else:
                            image_to_draw = moldsmal_attack_1
                    else:
                        # Шар из круговой атаки (moldsmal_attack_2)
                        if obs["state"] == 0:
                            image_to_draw = moldsmal_attack_2
                        else:
                            image_to_draw = moldsmal_attack_2

                    # Если это падающий шар
                    if obs["type"] == "falling" and not obs["has_exploded"]:
                        # Движение вниз
                        obs["y"] += obs["speed_y"]

                        # Проверяем, достигли ли точки взрыва
                        if obs["y"] >= obs["explosion_y"]:
                            # Создаем круговую атаку
                            num_circle_obstacles = 9
                            for i in range(num_circle_obstacles):
                                angle = 2 * math.pi * i / num_circle_obstacles
                                speed = random.uniform(2.0, 3.5)  # Случайная скорость разлета

                                obstacles.append({
                                    "type": "circle",  # Тип объекта: шар из круговой атаки
                                    "x": obs["x"],
                                    "y": obs["y"],
                                    "speed_x": math.cos(angle) * speed,
                                    "speed_y": math.sin(angle) * speed,
                                    "state": 0,
                                    "last_toggle": current_time_check,
                                    "image_type": 2  # Используем moldsmal_attack_2
                                })

                            # Удаляем исходный падающий шар
                            obstacles.remove(obs)
                            continue  # Переходим к следующему объекту

                    # Если это шар из круговой атаки
                    elif obs["type"] == "circle":
                        # Движение в направлении разлета
                        obs["x"] += obs["speed_x"]
                        obs["y"] += obs["speed_y"]

                        # Удаляем объекты, вылетевшие за пределы экрана
                        if (obs["x"] < -100 or obs["x"] > SCREEN_WIDTH + 100 or
                                obs["y"] < -100 or obs["y"] > SCREEN_HEIGHT + 100):
                            obstacles.remove(obs)
                            continue

                    # Отрисовка объекта
                    heart_rect = pygame.Rect(heart_pos[0], heart_pos[1], heart_image.get_width(),
                                             heart_image.get_height())

                    rect = image_to_draw.get_rect(center=(obs["x"], obs["y"]))
                    screen.blit(image_to_draw, rect.topleft)

                    # Проверка столкновения с сердцем
                    if rect.colliderect(heart_rect):
                        current_hp = max(0, current_hp - moldsmal_atk)
                        # Если это падающий шар, он взрывается при столкновении
                        if obs["type"] == "falling" and not obs["has_exploded"]:
                            # Создаем круговую атаку в месте столкновения
                            num_circle_obstacles = 9
                            for i in range(num_circle_obstacles):
                                angle = 2 * math.pi * i / num_circle_obstacles
                                speed = random.uniform(2.0, 3.5)

                                obstacles.append({
                                    "type": "circle",
                                    "x": obs["x"],
                                    "y": obs["y"],
                                    "speed_x": math.cos(angle) * speed,
                                    "speed_y": math.sin(angle) * speed,
                                    "state": 0,
                                    "last_toggle": current_time_check,
                                    "image_type": 2
                                })

                        # Удаляем объект при столкновении
                        obstacles.remove(obs)
                        continue

                # Проверка условий окончания атаки
                if current_hp == 0:
                    moldsmal_attacking = False
                    fade_to_music("ruins", 1000)
                    moldsmal = False
                    standard = True
                    all_collide = False
                    wave_active = True
                    attack_chosen = False
                    obstacles.clear()

                if elapsed_time >= moldsmal_attack_2_duration:
                    moldsmal_attacking = False
                    menu = True
                    all_collide = False
                    wave_active = True
                    attack_chosen = False
                    obstacles.clear()

        if done_mercy:
            screen.blit(load_enemies("moldsmal"), (550, 250))
            if is_migosp:
                screen.blit(load_enemies("migosp"), (850, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            if moldsmal_complemented:
                dialogue_completed = update_typing_text_with_delay(delta_time, moldsmal_mercy_mes_complemented)
            else:
                dialogue_completed = update_typing_text_with_delay(delta_time, moldsmal_mercy_mes_main)

            if dialogue_completed:
                if moldsmal_complemented:
                    money += 3
                done_mercy = False
                moldsmal = False
                standard = True
                is_migosp = False
                fade_to_music("ruins", 1000)
                ruins_pacifist_counter += 1

            draw_text(typing_text, 50, WHITE, 120, 475)

        if run_away_from_moldsmal:
            screen.blit(load_enemies("moldsmal"), (550, 250))
            if is_migosp:
                screen.blit(load_enemies("migosp"), (850, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
            draw_text("* Удалось сбежать...", 50, WHITE, 160, 475)
            current_time = time.time()
            blink_state = int((current_time - blink_start_time) * 4) % 2 == 0

            if blink_state:
                screen.blit(soul_run_1, (soul_run_start_pos_x, soul_run_start_pos_y))
            else:
                screen.blit(soul_run_2, (soul_run_start_pos_x, soul_run_start_pos_y))

            if soul_run_start_pos_x > -50:
                soul_run_start_pos_x -= 1
            else:
                run_away_from_moldsmal = False
                moldsmal = False
                fade_to_music("ruins", 1000)
                is_migosp = False
                standard = True
                soul_run_start_pos_x = 100

    # Battle with Napstablook
    if napstablook:
        # Быстрая обработка событий
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        fade_to_music("anticipation", 1000)
        screen.fill(BLACK)
        if napstablook_attacking:
            pygame.draw.rect(screen, WHITE, (580, 460, 380, 250), 8)
        else:
            pygame.draw.rect(screen, WHITE, (60, 450, 1440, 255), 10)

        pygame.draw.rect(screen, DARK_GREEN, (20, 20, 500, 420), 2)
        pygame.draw.rect(screen, DARK_GREEN, (20, 20, 390, 220), 2)
        pygame.draw.rect(screen, DARK_GREEN, (270, 20, 140, 420), 2)
        pygame.draw.rect(screen, DARK_GREEN, (408, 120, 112, 60), 2)
        pygame.draw.rect(screen, DARK_GREEN, (408, 120, 112, 30), 2)
        pygame.draw.rect(screen, DARK_GREEN, (408, 120, 57, 320), 2)
        pygame.draw.rect(screen, DARK_GREEN, (408, 238, 57, 202), 2)

        pygame.draw.rect(screen, DARK_GREEN, (1020, 20, 500, 420), 2)
        pygame.draw.rect(screen, DARK_GREEN, (1130, 20, 390, 220), 2)
        pygame.draw.rect(screen, DARK_GREEN, (1130, 20, 140, 420), 2)
        pygame.draw.rect(screen, DARK_GREEN, (1020, 120, 112, 60), 2)
        pygame.draw.rect(screen, DARK_GREEN, (1020, 120, 112, 30), 2)
        pygame.draw.rect(screen, DARK_GREEN, (1020, 120, 57, 320), 2)
        pygame.draw.rect(screen, DARK_GREEN, (1075, 238, 57, 202), 2)

        draw_text(name, 35, WHITE, 50, 710)
        draw_text(f"lvl {current_lvl}", 35, WHITE, 330, 710)
        draw_text("HP", 35, WHITE, 600, 710)
        draw_life_bar(screen, 660, 715, 50, 30, current_hp, player_hp)
        if current_hp >= 10:
            draw_text(f"{current_hp} / {player_hp}", 35, WHITE, 735, 710)
        if current_hp < 10:
            draw_text(f"0{current_hp} / {player_hp}", 35, WHITE, 735, 710)

        # Main menu with napstablook
        if menu:
            if napstablook_attack_counter == 0:
                draw_text("* На сцену выходит Напстаблук.", 50, WHITE, 120, 475)
            if napstablook_attack_counter >= 1 and napstablook_support_counter == 0 and not (threaten_before_opryatnoblook or threaten_after_opryatnoblook):
                draw_text("* Напстаблук притворяется спящим.", 50, WHITE, 120, 475)
            if napstablook_support_counter == 1:
                draw_text("* Напстаблук выглядит немного лучше.", 50, WHITE, 120, 475)
            if napstablook_support_counter == 2:
                draw_text("* Аплодисменты, кажется, снова\n  улучшили настроение Напстаблука.", 50, WHITE, 120, 475)
            if napstablook_support_counter == 3:
                draw_text("* Напстаблук с нетерпением\n  ожидает вашего ответа.", 50, WHITE, 120, 475)

            if napstablook_support_counter == 3:
                screen.blit(load_enemies("opryatnoblook"), (700, 161))
            else:
                screen.blit(load_enemies("napstabattle"), (700, 220))

            if action == 1:
                pygame.draw.rect(screen, YELLOW, (60, 760, 250, 80), 6)
                pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
                pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
                pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
                draw_text("БИТВА", 56, YELLOW, 130, 768)
                draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
                draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
                draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
                screen.blit(heart_image, (83, 786))

                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            action = min(action + 1, 4)
                        elif event.key == pygame.K_a:
                            action = max(action - 1, 1)
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            menu = False
                            battle_with_napstablook = True

            if action == 2:
                pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
                pygame.draw.rect(screen, YELLOW, (445, 760, 280, 80), 6)
                pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
                pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
                draw_text("БИТВА", 56, ORANGE, 130, 768)
                draw_text("ДЕЙСТВ", 56, YELLOW, 515, 768)
                draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
                draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
                screen.blit(heart_image, (468, 786))

                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            action = min(action + 1, 4)
                        elif event.key == pygame.K_a:
                            action = max(action - 1, 1)
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            menu = False
                            napstablook_action_1 = True

            if action == 3:
                pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
                pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
                pygame.draw.rect(screen, YELLOW, (860, 760, 220, 80), 6)
                pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
                draw_text("БИТВА", 56, ORANGE, 130, 768)
                draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
                draw_text("ВЕЩИ", 56, YELLOW, 930, 768)
                draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
                screen.blit(heart_image, (883, 786))

                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            action = min(action + 1, 4)
                        elif event.key == pygame.K_a:
                            action = max(action - 1, 1)
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            menu = False
                            napstablook_things = True

            if action == 4:
                pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
                pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
                pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
                pygame.draw.rect(screen, YELLOW, (1220, 760, 280, 80), 6)
                draw_text("БИТВА", 56, ORANGE, 130, 768)
                draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
                draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
                draw_text("ПОЩАДА", 56, YELLOW, 1290, 768)
                screen.blit(heart_image, (1243, 786))

                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            action = min(action + 1, 4)
                        elif event.key == pygame.K_a:
                            action = max(action - 1, 1)
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            menu = False
                            napstablook_mercy = True

        # Battle mode with napstablook
        if battle_with_napstablook:
            event_result = None
            screen.blit(load_enemies("napstabattle"), (700, 220))
            delta = clock.tick(60) / 1000.0

            # Update indicator pos
            if active_scale:
                indicator_pos += indicator_speed * delta

            # blinking indicator
            if blinking:
                current_time = time.time()
                if current_time - blink_start_time >= blink_duration:
                    blinking = False
                else:
                    blink_state = int((current_time - blink_start_time) * 10) % 2 == 0

            screen.blit(battle_scale, (70, 460))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            if indicator_pos >= bar_end:
                battle_with_napstablook = False
                menu = True
                indicator_pos = bar_start

            event_result = handle_events()
            if event_result is False:
                running = False
            elif event_result:
                kill.play()
                active_scale = False
                blinking = True
                blink_start_time = time.time()
                if indicator_pos < 750:
                    b = 2.0 * (indicator_pos - bar_start) / (750 - bar_start)
                elif indicator_pos > 800:
                    b = 2.0 * (bar_end - indicator_pos) / (bar_end - 800)
                else:
                    b = 2.2
                damage = calculate_damage(current_weapon, player_atk, napstablook_def, b)

            if active_scale:
                pygame.draw.rect(screen, WHITE, (
                    indicator_pos - indicator_width // 2, bar_y - indicator_height // 2, indicator_width,
                    indicator_height))
            elif blinking:
                napstablook_hp -= b * 0.04647
                if damage < 10:
                    draw_text(f"{damage}", 90, RED, 770, 60)
                elif 10 <= damage < 20:
                    draw_text(f"{damage}", 90, RED, 740, 60)
                elif damage >= 20:
                    draw_text(f"{damage}", 90, RED, 750, 60)
                draw_life_bar(screen, 720, 160, 140, 20, napstablook_hp, max_napstablook_hp)
                if blink_state:
                    pygame.draw.rect(screen, WHITE, (
                        indicator_pos - indicator_width // 2, bar_y - indicator_height // 2, indicator_width,
                        indicator_height))
                else:
                    screen.blit(damage_sprite, (760, 280))
            else:
                if napstablook_hp <= 0:
                    exp += 0
                    money += 0
                    current_lvl = calculate_lvl(exp)
                    player_hp, player_atk, player_def = calculate_stats(current_lvl)
                    battle_with_napstablook = False
                    victory = True
                    typing_text = ""
                else:
                    napstablook_end = time.time()
                    battle_with_napstablook = False
                    napstablook_attacking = True
                    active_scale = True
                    indicator_pos = bar_start

        # napstablook victory
        if victory:
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            if after_opryatnoblook:
                screen.blit(load_enemies("opryatnoblook"), (700, 161))
            else:
                screen.blit(load_enemies("napstabattle"), (700, 220))
            screen.blit(dialogue_cloud, (770, 200))

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, napstablook_ghost_mes)

            if dialogue_completed:
                victory = False
                true_victory = True

            draw_text(typing_text, 26, BLACK, 830, 215)

        if true_victory:
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, napstablook_defeated_mes)

            if dialogue_completed:
                fade_to_music("ruins", 1000)
                score += 1
                player_counter += 1
                true_victory = False
                napstablook = False
                standard = True
                active_scale = True
                indicator_pos = bar_start
                ruins_genocide_counter += 1
                napstablook_dead = True

            draw_text(typing_text, 50, WHITE, 120, 475)

        if napstablook_things:
            if napstablook_support_counter == 3:
                screen.blit(load_enemies("opryatnoblook"), (700, 161))
            else:
                screen.blit(load_enemies("napstabattle"), (700, 220))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            if froggit_things_action == 1:
                draw_text("СТРАНИЦА 1", 50, WHITE, 1050, 620)
                if len(inventory) >= 1:
                    draw_text(f"{inventory[0]['name']}", 50, WHITE, 160, 475)
                if len(inventory) >= 2:
                    draw_text(f"{inventory[1]['name']}", 50, WHITE, 160, 535)
                if len(inventory) >= 3:
                    draw_text(f"{inventory[2]['name']}", 50, WHITE, 780, 475)
                if len(inventory) >= 4:
                    draw_text(f"{inventory[3]['name']}", 50, WHITE, 780, 535)

                if froggit_selected_thing == 1:
                    screen.blit(heart_image, (100, 490))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_s and len(inventory) >= 2:
                                froggit_selected_thing += 1
                            elif event.key == pygame.K_d and len(inventory) >= 3:
                                froggit_selected_thing += 2
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                moldsmal_things = False
                                menu = True

                if froggit_selected_thing == 2:
                    screen.blit(heart_image, (100, 550))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_w:
                                froggit_selected_thing -= 1
                            elif event.key == pygame.K_d and len(inventory) >= 4:
                                froggit_selected_thing += 2
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                moldsmal_things = False
                                menu = True

                if froggit_selected_thing == 3:
                    screen.blit(heart_image, (720, 490))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_a:
                                froggit_selected_thing -= 2
                            elif event.key == pygame.K_s and len(inventory) >= 4:
                                froggit_selected_thing += 1
                            elif event.key == pygame.K_d and len(inventory) >= 5:
                                froggit_selected_thing += 2
                                froggit_things_action = 2
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                moldsmal_things = False
                                menu = True

                if froggit_selected_thing == 4:
                    screen.blit(heart_image, (720, 550))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_w:
                                froggit_selected_thing -= 1
                            elif event.key == pygame.K_a:
                                froggit_selected_thing -= 2
                            elif event.key == pygame.K_d and len(inventory) >= 5:
                                froggit_selected_thing += 1
                                froggit_things_action = 2
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                moldsmal_things = False
                                menu = True

            if froggit_things_action == 2:
                draw_text("СТРАНИЦА 2", 50, WHITE, 1050, 620)
                if len(inventory) >= 5:
                    draw_text(f"{inventory[4]['name']}", 50, WHITE, 160, 475)
                if len(inventory) >= 6:
                    draw_text(f"{inventory[5]['name']}", 50, WHITE, 160, 535)
                if len(inventory) >= 7:
                    draw_text(f"{inventory[6]['name']}", 50, WHITE, 780, 475)
                if len(inventory) >= 8:
                    draw_text(f"{inventory[7]['name']}", 50, WHITE, 780, 535)

                if froggit_selected_thing == 5:
                    screen.blit(heart_image, (100, 490))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_s and len(inventory) >= 6:
                                froggit_selected_thing += 1
                            elif event.key == pygame.K_d and len(inventory) >= 7:
                                froggit_selected_thing += 2
                            elif event.key == pygame.K_a:
                                froggit_selected_thing -= 1
                                froggit_things_action = 1
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                napstablook_things = False
                                menu = True

                if froggit_selected_thing == 6:
                    screen.blit(heart_image, (100, 550))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_w:
                                froggit_selected_thing -= 1
                            elif event.key == pygame.K_d and len(inventory) >= 8:
                                froggit_selected_thing += 2
                            elif event.key == pygame.K_a:
                                froggit_selected_thing -= 2
                                froggit_things_action = 1
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                napstablook_things = False
                                menu = True

                if froggit_selected_thing == 7:
                    screen.blit(heart_image, (720, 490))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_a:
                                froggit_selected_thing -= 2
                            elif event.key == pygame.K_s and len(inventory) >= 8:
                                froggit_selected_thing += 1
                            elif event.key == pygame.K_d and len(inventory) >= 7:
                                froggit_selected_thing += 2
                                froggit_things_action = 2
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                napstablook_things = False
                                menu = True

                if froggit_selected_thing == 8:
                    screen.blit(heart_image, (720, 550))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_w:
                                froggit_selected_thing -= 1
                            elif event.key == pygame.K_a:
                                froggit_selected_thing -= 2
                            elif event.key == pygame.K_d and len(inventory) >= 7:
                                froggit_selected_thing += 1
                                froggit_things_action = 2
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                napstablook_things = False
                                menu = True

            if froggit_thing_used:
                delta_time = clock.tick(60) / 1000.0

                if inventory[froggit_selected_thing - 1]["type"] == "food":
                    string = [f"{inventory[0]['name']} была съедена."]
                else:
                    string = [f"{inventory[0]['name']} было экипировано."]

                dialogue_completed = update_typing_text_with_delay(delta_time, string)

                if dialogue_completed:
                    if inventory[froggit_selected_thing - 1]["type"] == "food":
                        current_hp = min(player_hp, current_hp + inventory[froggit_selected_thing - 1]["value"])
                    elif inventory[froggit_selected_thing - 1]["type"] == "weapon":
                        current_weapon = inventory[froggit_selected_thing - 1]["value"]
                    else:
                        current_armor = inventory[froggit_selected_thing - 1]["value"]
                    remove_item_from_inventory(inventory, inventory[froggit_selected_thing - 1]["name"], 1)
                    froggit_thing_used = False
                    froggit_selected_thing = 1
                    froggit_things_action = 1
                    napstablook_things = False
                    napstablook_attacking = True
                    typing_text = ""

                draw_text(typing_text, 50, WHITE, 120, 475)

        if napstablook_action_1:
            if napstablook_support_counter == 3:
                screen.blit(load_enemies("opryatnoblook"), (700, 161))
            else:
                screen.blit(load_enemies("napstabattle"), (700, 220))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
            draw_text("* Напстаблук", 50, WHITE, 160, 475)
            screen.blit(heart_image, (100, 490))
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN or event.key == pygame.K_z:
                        napstablook_action_1 = False
                        napstablook_action_2 = True
                    elif event.key == pygame.K_BACKSPACE:
                        napstablook_action_1 = False
                        menu = True

        if napstablook_action_2:
            if napstablook_support_counter == 3:
                screen.blit(load_enemies("opryatnoblook"), (700, 161))
            else:
                screen.blit(load_enemies("napstabattle"), (700, 220))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
            draw_text("* Проверить", 50, WHITE, 160, 475)
            draw_text("* Угрожать", 50, WHITE, 690, 475)
            draw_text("* Флиртовать", 50, WHITE, 160, 545)
            draw_text("* Поддержать", 50, WHITE, 690, 545)

            if talking_napstablook == 1:
                screen.blit(heart_image, (100, 490))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            talking_napstablook += 1
                        elif event.key == pygame.K_s:
                            talking_napstablook += 2
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            napstablook_action_2 = False
                            check_napstablook = True
                        elif event.key == pygame.K_BACKSPACE:
                            napstablook_action_2 = False
                            napstablook_action_1 = True

            if talking_napstablook == 2:
                screen.blit(heart_image, (630, 490))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_a:
                            talking_napstablook -= 1
                        if event.key == pygame.K_s:
                            talking_napstablook += 2
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            napstablook_action_2 = False
                            threaten_napstablook = True
                        elif event.key == pygame.K_BACKSPACE:
                            napstablook_action_2 = False
                            napstablook_action_1 = True

            if talking_napstablook == 3:
                screen.blit(heart_image, (100, 560))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_w:
                            talking_napstablook -= 2
                        elif event.key == pygame.K_d:
                            talking_napstablook += 1
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            napstablook_action_2 = False
                            flirt_napstablook = True
                        elif event.key == pygame.K_BACKSPACE:
                            napstablook_action_2 = False
                            napstablook_action_1 = True

            if talking_napstablook == 4:
                screen.blit(heart_image, (630, 560))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_w:
                            talking_napstablook -= 2
                        elif event.key == pygame.K_a:
                            talking_napstablook -= 1
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            napstablook_action_2 = False
                            support_napstablook = True
                        elif event.key == pygame.K_BACKSPACE:
                            napstablook_action_2 = False
                            napstablook_action_1 = True

        if check_napstablook:
            if napstablook_support_counter == 3:
                screen.blit(load_enemies("opryatnoblook"), (700, 161))
            else:
                screen.blit(load_enemies("napstabattle"), (700, 220))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, napstablook_mes_check)

            if dialogue_completed:
                froggit_end = time.time()
                check_napstablook = False
                napstablook_attacking = True
                napstablook_checked = True

            draw_text(typing_text, 50, WHITE, 120, 475)

        if flirt_napstablook:
            if napstablook_support_counter >= 3:
                screen.blit(load_enemies("opryatnoblook"), (700, 161))
            else:
                screen.blit(load_enemies("napstabattle"), (700, 220))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            if napstablook_support_counter == 3:
                dialogue_completed = update_typing_text_with_delay(delta_time, ["о нет..."])
                screen.blit(dialogue_cloud, (880, 250))
            else:
                dialogue_completed = update_typing_text_with_delay(delta_time, [""])

            if dialogue_completed:
                napstablook_flirted = True
                flirt_napstablook = False
                napstablook_attacking = True
                if napstablook_support_counter == 3:
                    if not threaten_before_opryatnoblook or not threaten_after_opryatnoblook:
                        napstablook_support_counter += 1
                    napstablook_attacking = False
                    napstablook = False
                    standard = True
                    napstablook_mercy_end = True

            if napstablook_support_counter == 3:
                draw_text(typing_text, 26, BLACK, 950, 265)
            else:
                draw_text(typing_text, 50, WHITE, 120, 475)

        if threaten_napstablook:
            screen.blit(load_enemies("napstabattle"), (700, 220))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, [""])

            if dialogue_completed:
                if 0 < napstablook_support_counter < 3:
                    threaten_before_opryatnoblook = True
                    napstablook_intensive_attack = True
                    napstablook_support_counter = 0
                if napstablook_support_counter >= 3:
                    threaten_after_opryatnoblook = True
                    napstablook_intensive_attack = True
                    napstablook_support_counter = 0
                froggit_end = time.time()
                threaten_napstablook = False
                napstablook_attacking = True
                napstablook_threaten = True

            draw_text(typing_text, 26, BLACK, 950, 265)

        if support_napstablook:
            if napstablook_support_counter >= 3:
                screen.blit(load_enemies("opryatnoblook"), (700, 161))
            else:
                screen.blit(load_enemies("napstabattle"), (700, 220))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            if napstablook_support_counter == 0 and not (threaten_before_opryatnoblook or threaten_after_opryatnoblook):
                dialogue_completed = update_typing_text_with_delay(delta_time, napstablook_mes_support_1)
            if napstablook_support_counter == 1:
                dialogue_completed = update_typing_text_with_delay(delta_time, napstablook_mes_support_2)
            if napstablook_support_counter == 2:
                dialogue_completed = update_typing_text_with_delay(delta_time, napstablook_mes_support_3)
            if napstablook_support_counter == 3:
                dialogue_completed = update_typing_text_with_delay(delta_time, ["ой-ёй"])
                screen.blit(dialogue_cloud, (880, 250))
            if threaten_before_opryatnoblook or threaten_after_opryatnoblook:
                dialogue_completed = update_typing_text_with_delay(delta_time, ["Вы пытаетесь утешить Напстаблука..."])

            if dialogue_completed:
                if threaten_before_opryatnoblook:
                    support_after_threaten += 1
                if support_after_threaten >= 6:
                    napstablook_intensive_attack = False
                if support_after_threaten >= 8:
                    threaten_before_opryatnoblook = False
                froggit_end = time.time()
                support_napstablook = False
                napstablook_attacking = True
                if not threaten_before_opryatnoblook and not threaten_after_opryatnoblook:
                    napstablook_support_counter += 1
                if napstablook_support_counter == 4:
                    napstablook_attacking = False
                    napstablook = False
                    standard = True
                    napstablook_mercy_end = True

            if napstablook_support_counter == 3:
                draw_text(typing_text, 26, BLACK, 950, 265)
            else:
                draw_text(typing_text, 50, WHITE, 120, 475)

        if napstablook_mercy:
            if after_opryatnoblook:
                screen.blit(load_enemies("opryatnoblook"), (700, 161))
            else:
                screen.blit(load_enemies("napstabattle"), (700, 220))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
            if napstablook_supported:
                draw_text("* Пощадить", 50, YELLOW, 160, 475)
            else:
                draw_text("* Пощадить", 50, WHITE, 160, 475)

            if mercy_napstablook_action == 1:
                screen.blit(heart_image, (100, 490))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if (event.key == pygame.K_RETURN or event.key == pygame.K_z) and napstablook_supported:
                            napstablook_mercy = False
                            done_mercy = True
                            typing_text = ""
                        elif event.key == pygame.K_BACKSPACE:
                            napstablook_mercy = False
                            menu = True

        if napstablook_attacking:
            if napstablook_support_counter == 3:
                screen.blit(load_enemies("opryatnoblook"), (700, 161))
            else:
                screen.blit(load_enemies("napstabattle"), (700, 220))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            # Move the soul
            if keys[pygame.K_a] and heart_pos[0] > 590:
                heart_pos[0] -= heart_speed
            if keys[pygame.K_d] and heart_pos[0] < 920:
                heart_pos[0] += heart_speed
            if keys[pygame.K_w] and heart_pos[1] > 470:
                heart_pos[1] -= heart_speed
            if keys[pygame.K_s] and heart_pos[1] < 670:
                heart_pos[1] += heart_speed

            if not attack_chosen:
                napstablook_attack = random.choice([1, 2])
                if napstablook_attack_counter == 1:
                    napstablook_attack = 3
                if napstablook_support_counter == 3:
                    napstablook_attack = 4
                attack_chosen = True

            if napstablook_attack == 1 and wave_active:
                delta_time = clock.tick(60) / 1000.0
                if napstablook_checked:
                    dialogue_completed = update_typing_text_without_delay(delta_time, napstablook_mes_check_cloud)
                if napstablook_flirted:
                    dialogue_completed = update_typing_text_without_delay(delta_time, napstablook_mes_flirt_cloud)
                if napstablook_threaten and not (threaten_before_opryatnoblook or threaten_after_opryatnoblook):
                    dialogue_completed = update_typing_text_without_delay(delta_time, napstablook_mes_threaten_cloud)
                if threaten_before_opryatnoblook or threaten_after_opryatnoblook:
                    dialogue_completed = update_typing_text_with_delay(delta_time, ["Я так и знал..."])
                screen.blit(dialogue_cloud, (880, 250))

                if dialogue_completed:
                    napstablook_checked = False
                    napstablook_flirted = False
                    napstablook_threaten = False
                    obstacles.clear()
                    napstablook_attack_1_timer = pygame.time.get_ticks()
                    napstablook_attack_1_duration = 10000
                    napstablook_attack_1_spawn_timer = pygame.time.get_ticks()
                    wave_active = False

                draw_text(typing_text, 26, BLACK, 950, 265)

            if napstablook_attack == 1 and not wave_active:
                current_time = pygame.time.get_ticks()
                elapsed_time = current_time - napstablook_attack_1_timer

                if napstablook_intensive_attack:
                    napstablook_attack_1_intensity = 700
                else:
                    napstablook_attack_1_intensity = 2000

                if current_time - napstablook_attack_1_spawn_timer > napstablook_attack_1_intensity:
                    for _ in range(2):
                        start_x = random.randint(730, 770)

                        target_x = 595 if random.random() < 0.5 else 945

                        obstacles.append({
                            "x": start_x,
                            "y": 300,
                            "speed_y": random.uniform(2.5, 3.5),
                            "speed_x": random.uniform(3.5, 4.5),
                            "target_x": target_x,
                            "direction": "down",
                            "state": 0,
                            "last_toggle": current_time,
                            "current_moving_axis": "y",
                        })
                    napstablook_attack_1_spawn_timer = current_time

                # Обработка движения и состояния объектов
                for obs in obstacles[:]:
                    current_time_check = pygame.time.get_ticks()

                    # Смена состояния для анимации (всегда работает)
                    if current_time_check - obs["last_toggle"] > 50:
                        obs["state"] = 1 - obs["state"]
                        obs["last_toggle"] = current_time_check

                    # Выбор спрайта в зависимости от текущей оси движения
                    if obs["current_moving_axis"] == "y":
                        # Движение по Y - используем вертикальные спрайты
                        image_to_draw = napst_vert_atk_1 if obs["state"] == 0 else napst_vert_atk_2
                    else:
                        # Движение по X - используем горизонтальные спрайты
                        image_to_draw = napst_horiz_atk_1 if obs["state"] == 0 else napst_horiz_atk_2

                    # Обработка движения в зависимости от направления
                    if obs["direction"] == "down":
                        # Движение вниз по Y
                        obs["current_moving_axis"] = "y"
                        obs["y"] += obs["speed_y"]

                        if obs["y"] >= 695:
                            obs["direction"] = "horizontal_left" if obs["target_x"] < obs["x"] else "horizontal_right"

                    elif obs["direction"] in ["horizontal_left", "horizontal_right"]:
                        # Движение влево или вправо по X
                        obs["current_moving_axis"] = "x"

                        if obs["direction"] == "horizontal_left":  # Двигаемся влево
                            obs["x"] -= obs["speed_x"]
                            if obs["x"] <= obs["target_x"]:
                                obs["x"] = obs["target_x"]
                                obs["direction"] = "up"
                        else:  # Двигаемся вправо
                            obs["x"] += obs["speed_x"]
                            if obs["x"] >= obs["target_x"]:
                                obs["x"] = obs["target_x"]
                                obs["direction"] = "up"

                    elif obs["direction"] == "up":
                        # Поднимаемся по Y до вертикальной координаты сердца
                        obs["current_moving_axis"] = "y"
                        obs["y"] -= obs["speed_y"]
                        if obs["y"] <= heart_pos[1]:  # Достигли вертикальной координаты сердца
                            obs["y"] = heart_pos[1]
                            obs["direction"] = "to_heart_x"

                    elif obs["direction"] == "to_heart_x":
                        # Движение к сердцу по X
                        obs["current_moving_axis"] = "x"

                        if obs["x"] < heart_pos[0]:  # Сердце справа
                            obs["x"] += obs["speed_x"]
                            if obs["x"] >= heart_pos[0]:
                                obs["x"] = heart_pos[0]
                                obs["direction"] = "to_heart_y"
                        else:  # Сердце слева
                            obs["x"] -= obs["speed_x"]
                            if obs["x"] <= heart_pos[0]:
                                obs["x"] = heart_pos[0]
                                obs["direction"] = "to_heart_y"

                    elif obs["direction"] == "to_heart_y":
                        # Движение вниз к сердцу по Y (после достижения его X координаты)
                        obs["current_moving_axis"] = "y"
                        obs["y"] += obs["speed_y"]

                        # Проверяем, достигли ли сердца по Y
                        if obs["y"] >= heart_pos[1]:
                            obs["y"] = heart_pos[1]
                            obs["direction"] = "down_after_heart"

                    elif obs["direction"] == "down_after_heart":
                        # Движение вниз по Y после достижения сердца
                        obs["current_moving_axis"] = "y"
                        obs["y"] += obs["speed_y"]

                        # Удаляем объект, если ушел за нижнюю границу экрана
                        if obs["y"] >= SCREEN_HEIGHT + 100:
                            obstacles.remove(obs)
                            continue

                    # Отрисовка объекта
                    rect = image_to_draw.get_rect(center=(obs["x"], obs["y"]))
                    screen.blit(image_to_draw, rect.topleft)

                    # Проверка столкновения с сердцем (когда объект движется к сердцу)
                    if obs["direction"] in ["to_heart_x", "to_heart_y", "down_after_heart"]:
                        heart_rect = pygame.Rect(heart_pos[0], heart_pos[1],
                                                 heart_image.get_width(), heart_image.get_height())
                        if rect.colliderect(heart_rect):
                            current_hp = max(0, current_hp - napstablook_atk)
                            obstacles.remove(obs)
                            continue

                    # Удаляем объект, если он вышел за границы экрана (кроме направления down_after_heart)
                    if (obs["direction"] != "down_after_heart" and
                            (obs["x"] < 0 or obs["x"] > SCREEN_WIDTH or obs["y"] < 0 or obs["y"] > SCREEN_HEIGHT)):
                        obstacles.remove(obs)
                        continue

                if current_hp == 0:
                    napstablook_attacking = False
                    fade_to_music("ruins", 1000)
                    napstablook = False
                    standard = True
                    all_collide = False
                    wave_active = True
                    attack_chosen = False

                if elapsed_time >= napstablook_attack_1_duration:
                    napstablook_attacking = False
                    menu = True
                    all_collide = False
                    wave_active = True
                    attack_chosen = False
                    action = 1
                    talking_napstablook = 1
                    napstablook_attack_counter += 1
                    obstacles.clear()

            if napstablook_attack == 2 and wave_active:
                delta_time = clock.tick(60) / 1000.0
                if napstablook_checked:
                    dialogue_completed = update_typing_text_without_delay(delta_time, napstablook_mes_check_cloud)
                if napstablook_flirted:
                    dialogue_completed = update_typing_text_without_delay(delta_time, napstablook_mes_flirt_cloud)
                if napstablook_threaten and not (threaten_before_opryatnoblook or threaten_after_opryatnoblook):
                    dialogue_completed = update_typing_text_without_delay(delta_time, napstablook_mes_threaten_cloud)
                if threaten_before_opryatnoblook or threaten_after_opryatnoblook:
                    dialogue_completed = update_typing_text_with_delay(delta_time, ["Я так и знал..."])
                screen.blit(dialogue_cloud, (880, 250))

                if dialogue_completed:
                    napstablook_checked = False
                    napstablook_flirted = False
                    napstablook_threaten = False
                    obstacles.clear()
                    napstablook_attack_2_timer = pygame.time.get_ticks()
                    napstablook_attack_2_duration = 10000
                    napstablook_attack_2_spawn_timer = pygame.time.get_ticks()
                    wave_active = False

                draw_text(typing_text, 26, BLACK, 950, 265)

            if napstablook_attack == 2 and not wave_active:
                current_time = pygame.time.get_ticks()
                elapsed_time = current_time - napstablook_attack_2_timer

                if napstablook_intensive_attack:
                    napstablook_attack_2_intensity = 10
                else:
                    napstablook_attack_2_intensity = 200

                if current_time - napstablook_attack_2_spawn_timer > napstablook_attack_2_intensity:
                    # Случайные параметры параболы
                    parabola_coefficient = random.uniform(1, 10)  # Коэффициент a в y = ax^2
                    direction = random.choice(["left", "right"])  # Левая или правая ветвь

                    # Начальная позиция (вершина параболы)
                    start_x = random.choice([740, 780])  # Случайная X-координата вершины
                    start_y = 280  # Вершина всегда на y=300

                    # Задаем направление движения в зависимости от ветви
                    if direction == "left":
                        speed_x = -random.uniform(2.0, 4.0)  # Двигаемся влево
                        parabola_start_x = 0  # Относительный X для параболы (начинаем с 0)
                    else:  # right
                        speed_x = random.uniform(2.0, 4.0)  # Двигаемся вправо
                        parabola_start_x = 0

                    obstacles.append({
                        "type": "parabola",  # Тип объекта: параболическое движение
                        "x": start_x,
                        "y": start_y,
                        "start_x": start_x,  # Запоминаем начальную X для отсчета времени
                        "start_y": start_y,
                        "a": parabola_coefficient,  # Коэффициент параболы
                        "direction": direction,  # Левая или правая ветвь
                        "speed_x": speed_x,  # Скорость движения по X
                        "parabola_x": parabola_start_x,  # Относительная X-координата для параболы
                        "state": 0,
                        "last_toggle": current_time,
                        "sprite_index": 0,  # Индекс спрайта для анимации
                        "sprite_timer": current_time,
                    })
                    napstablook_attack_2_spawn_timer = current_time

                # Обработка движения и состояния объектов
                for obs in obstacles[:]:
                    current_time_check = pygame.time.get_ticks()

                    # Анимация смены спрайтов
                    if obs["type"] == "parabola":
                        if current_time_check - obs["sprite_timer"] > 150:  # Медленнее меняем спрайты
                            obs["sprite_index"] = (obs["sprite_index"] + 1) % 2
                            obs["sprite_timer"] = current_time_check

                        # Выбор спрайта в зависимости от индекса
                        if obs["sprite_index"] == 0:
                            image_to_draw = napst_atk_3
                        else:
                            image_to_draw = napst_atk_3

                    # Движение по параболической траектории
                    if obs["type"] == "parabola":
                        # Увеличиваем относительную X-координату для параболы
                        obs["parabola_x"] += abs(obs["speed_x"]) * 0.05  # Небольшой шаг для плавности

                        # Вычисляем Y по параболической формуле: y = a*x^2 + start_y
                        # x^2 дает параболу, a определяет крутизну
                        obs["y"] = obs["a"] * (obs["parabola_x"] ** 2) + obs["start_y"]

                        # Двигаемся по X согласно направлению
                        obs["x"] += obs["speed_x"]

                        # Проверяем, ушли ли за нижнюю границу экрана
                        if obs["y"] > 1200:  # Исчезают при y=1200
                            obstacles.remove(obs)
                            continue

                        # Также удаляем если ушли слишком далеко вбок
                        if obs["x"] < -100 or obs["x"] > SCREEN_WIDTH + 100:
                            obstacles.remove(obs)
                            continue

                    # Отрисовка объекта
                    heart_rect = pygame.Rect(heart_pos[0], heart_pos[1],
                                             heart_image.get_width(), heart_image.get_height())

                    rect = image_to_draw.get_rect(center=(obs["x"], obs["y"]))
                    screen.blit(image_to_draw, rect.topleft)

                    # Проверка столкновения с сердцем
                    if rect.colliderect(heart_rect):
                        current_hp = max(0, current_hp - napstablook_atk)
                        obstacles.remove(obs)
                        continue

                # Проверка условий окончания атаки
                if current_hp == 0:
                    napstablook_attacking = False
                    fade_to_music("ruins", 1000)
                    napstablook = False
                    standard = True
                    all_collide = False
                    wave_active = True
                    attack_chosen = False
                    obstacles.clear()

                if elapsed_time >= napstablook_attack_2_duration:
                    napstablook_attacking = False
                    menu = True
                    all_collide = False
                    wave_active = True
                    attack_chosen = False
                    action = 1
                    talking_napstablook = 1
                    napstablook_attack_counter += 1
                    obstacles.clear()

            if napstablook_attack == 3 and wave_active:
                obstacles.clear()
                napstablook_attack_3_timer = pygame.time.get_ticks()
                napstablook_attack_3_duration = 7000
                wave_active = False

            if napstablook_attack == 3 and not wave_active:
                current_time = pygame.time.get_ticks()
                elapsed_time = current_time - napstablook_attack_3_timer

                attack_pos_x = random.choice([618, 619, 620, 621, 622])
                attack_pos_y = random.choice([498, 499, 500, 501, 502])

                draw_text("Я НЕ В\nНАСТРОЕНИИ\nСЕЙЧАС ДЛЯ\nЭТОГО. ИЗВИНИТЕ.", 35, GRAY, attack_pos_x, attack_pos_y)

                if elapsed_time >= napstablook_attack_3_duration:
                    napstablook_attacking = False
                    menu = True
                    all_collide = False
                    wave_active = True
                    attack_chosen = False
                    action = 1
                    talking_napstablook = 1
                    napstablook_attack_counter += 1
                    obstacles.clear()

            if napstablook_attack == 4 and wave_active:
                delta_time = clock.tick(60) / 1000.0
                if napstablook_checked:
                    dialogue_completed = update_typing_text_without_delay(delta_time, napstablook_mes_check_cloud)
                if napstablook_flirted:
                    dialogue_completed = update_typing_text_without_delay(delta_time, napstablook_mes_flirt_cloud)
                if napstablook_threaten:
                    dialogue_completed = update_typing_text_without_delay(delta_time, napstablook_mes_threaten_cloud)
                screen.blit(dialogue_cloud, (880, 250))

                if dialogue_completed:
                    napstablook_checked = False
                    napstablook_flirted = False
                    napstablook_threaten = False
                    obstacles.clear()
                    napstablook_attack_2_timer = pygame.time.get_ticks()
                    napstablook_attack_2_duration = 10000
                    napstablook_attack_2_spawn_timer = pygame.time.get_ticks()
                    wave_active = False

                draw_text(typing_text, 26, BLACK, 950, 265)

            if napstablook_attack == 4 and not wave_active:
                current_time = pygame.time.get_ticks()
                elapsed_time = current_time - napstablook_attack_2_timer

                if current_time - napstablook_attack_2_spawn_timer > 100:
                    # Случайные параметры параболы
                    parabola_coefficient = random.uniform(1, 10)  # Коэффициент a в y = ax^2
                    direction = random.choice(["left", "right"])  # Левая или правая ветвь

                    # Начальная позиция (вершина параболы)
                    start_x = random.randint(760, 770)  # Случайная X-координата вершины
                    start_y = 300  # Вершина всегда на y=300

                    # Задаем направление движения в зависимости от ветви
                    if direction == "left":
                        speed_x = -random.uniform(2.0, 4.0)  # Двигаемся влево
                        parabola_start_x = 0  # Относительный X для параболы (начинаем с 0)
                    else:  # right
                        speed_x = random.uniform(2.0, 4.0)  # Двигаемся вправо
                        parabola_start_x = 0

                    obstacles.append({
                        "type": "parabola",  # Тип объекта: параболическое движение
                        "x": start_x,
                        "y": start_y,
                        "start_x": start_x,  # Запоминаем начальную X для отсчета времени
                        "start_y": start_y,
                        "a": parabola_coefficient,  # Коэффициент параболы
                        "direction": direction,  # Левая или правая ветвь
                        "speed_x": speed_x,  # Скорость движения по X
                        "parabola_x": parabola_start_x,  # Относительная X-координата для параболы
                        "state": 0,
                        "last_toggle": current_time,
                        "sprite_index": 0,  # Индекс спрайта для анимации
                        "sprite_timer": current_time,
                    })
                    napstablook_attack_2_spawn_timer = current_time

                # Обработка движения и состояния объектов
                for obs in obstacles[:]:
                    current_time_check = pygame.time.get_ticks()

                    # Анимация смены спрайтов
                    if obs["type"] == "parabola":
                        if current_time_check - obs["sprite_timer"] > 150:  # Медленнее меняем спрайты
                            obs["sprite_index"] = (obs["sprite_index"] + 1) % 2
                            obs["sprite_timer"] = current_time_check

                        # Выбор спрайта в зависимости от индекса
                        if obs["sprite_index"] == 0:
                            image_to_draw = napst_atk_4
                        else:
                            image_to_draw = napst_atk_4

                    # Движение по параболической траектории
                    if obs["type"] == "parabola":
                        # Увеличиваем относительную X-координату для параболы
                        obs["parabola_x"] += abs(obs["speed_x"]) * 0.05  # Небольшой шаг для плавности

                        # Вычисляем Y по параболической формуле: y = a*x^2 + start_y
                        # x^2 дает параболу, a определяет крутизну
                        obs["y"] = obs["start_y"] - obs["a"] * (obs["parabola_x"] ** 2)

                        # Двигаемся по X согласно направлению
                        obs["x"] += obs["speed_x"]

                        # Проверяем, ушли ли за нижнюю границу экрана
                        if obs["y"] < -100:
                            obstacles.remove(obs)
                            continue

                        # Также удаляем если ушли слишком далеко вбок
                        if obs["x"] < -100 or obs["x"] > SCREEN_WIDTH + 100:
                            obstacles.remove(obs)
                            continue

                    # Отрисовка объекта
                    heart_rect = pygame.Rect(heart_pos[0], heart_pos[1],
                                             heart_image.get_width(), heart_image.get_height())

                    rect = image_to_draw.get_rect(center=(obs["x"], obs["y"]))
                    screen.blit(image_to_draw, rect.topleft)

                    # Проверка столкновения с сердцем
                    if rect.colliderect(heart_rect):
                        current_hp = max(0, current_hp - napstablook_atk)
                        obstacles.remove(obs)
                        continue

                # Проверка условий окончания атаки
                if current_hp == 0:
                    napstablook_attacking = False
                    fade_to_music("ruins", 1000)
                    napstablook = False
                    standard = True
                    all_collide = False
                    wave_active = True
                    attack_chosen = False
                    obstacles.clear()

                if elapsed_time >= napstablook_attack_2_duration:
                    napstablook_attacking = False
                    menu = True
                    all_collide = False
                    wave_active = True
                    attack_chosen = False
                    action = 1
                    talking_napstablook = 1
                    napstablook_attack_counter += 1
                    after_opryatnoblook = True
                    obstacles.clear()

            # Draw the soul
            screen.blit(heart_image, heart_pos)

        if done_mercy:
            if after_opryatnoblook:
                screen.blit(load_enemies("opryatnoblook"), (700, 161))
            else:
                screen.blit(load_enemies("napstabattle"), (700, 220))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, napstablook_mes_mercy)

            if dialogue_completed:
                done_mercy = False
                napstablook = False
                standard = True
                napstablook_dead = True
                fade_to_music("ruins", 1000)
                ruins_pacifist_counter += 1

            draw_text(typing_text, 50, WHITE, 120, 475)

    # Battle with Vegetoid
    if vegetoid:
        # Быстрая обработка событий
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        fade_to_music("anticipation", 1000)

        screen.fill(BLACK)
        if vegetoid_attacking:
            if vegetoid_attack == 1:
                pygame.draw.rect(screen, WHITE, (580, 460, 380, 250), 8)
            else:
                pygame.draw.rect(screen, WHITE, (645, 460, 250, 250), 8)
        else:
            pygame.draw.rect(screen, WHITE, (60, 450, 1440, 255), 10)

        pygame.draw.rect(screen, DARK_GREEN, (20, 20, 1500, 420), 2)
        pygame.draw.rect(screen, DARK_GREEN, (270, 20, 250, 420), 2)
        pygame.draw.rect(screen, DARK_GREEN, (520, 20, 250, 420), 2)
        pygame.draw.rect(screen, DARK_GREEN, (1020, 20, 250, 420), 2)
        pygame.draw.rect(screen, DARK_GREEN, (20, 230, 1500, 210), 2)

        draw_text(name, 35, WHITE, 50, 710)
        draw_text(f"lvl {current_lvl}", 35, WHITE, 330, 710)
        draw_text("HP", 35, WHITE, 600, 710)
        draw_life_bar(screen, 660, 715, 50, 30, current_hp, player_hp)
        if current_hp >= 10:
            draw_text(f"{current_hp} / {player_hp}", 35, WHITE, 735, 710)
        if current_hp < 10:
            draw_text(f"0{current_hp} / {player_hp}", 35, WHITE, 735, 710)

        # Main menu with vegetoid
        if menu:
            draw_text("* Вегетоид вылез из-под земли!", 50, WHITE, 120, 475)

            screen.blit(load_enemies("vegetoid_battle"), (550, 250))
            if is_migosp:
                screen.blit(load_enemies("migosp"), (850, 250))

            if vegetoid_green_ate or vegetoid_ate:
                vegetoid_hp = 0

            if action == 1:
                pygame.draw.rect(screen, YELLOW, (60, 760, 250, 80), 6)
                pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
                pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
                pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
                draw_text("БИТВА", 56, YELLOW, 130, 768)
                draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
                draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
                draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
                screen.blit(heart_image, (83, 786))

                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            action = min(action + 1, 4)
                        elif event.key == pygame.K_a:
                            action = max(action - 1, 1)
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            menu = False
                            if is_migosp:
                                check_battle = True
                            else:
                                battle_with_vegetoid = True

            if action == 2:
                pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
                pygame.draw.rect(screen, YELLOW, (445, 760, 280, 80), 6)
                pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
                pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
                draw_text("БИТВА", 56, ORANGE, 130, 768)
                draw_text("ДЕЙСТВ", 56, YELLOW, 515, 768)
                draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
                draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
                screen.blit(heart_image, (468, 786))

                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            action = min(action + 1, 4)
                        elif event.key == pygame.K_a:
                            action = max(action - 1, 1)
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            menu = False
                            vegetoid_action_1 = True

            if action == 3:
                pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
                pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
                pygame.draw.rect(screen, YELLOW, (860, 760, 220, 80), 6)
                pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
                draw_text("БИТВА", 56, ORANGE, 130, 768)
                draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
                draw_text("ВЕЩИ", 56, YELLOW, 930, 768)
                draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
                screen.blit(heart_image, (883, 786))

                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            action = min(action + 1, 4)
                        elif event.key == pygame.K_a:
                            action = max(action - 1, 1)
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            menu = False
                            vegetoid_things = True

            if action == 4:
                pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
                pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
                pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
                pygame.draw.rect(screen, YELLOW, (1220, 760, 280, 80), 6)
                draw_text("БИТВА", 56, ORANGE, 130, 768)
                draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
                draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
                draw_text("ПОЩАДА", 56, YELLOW, 1290, 768)
                screen.blit(heart_image, (1243, 786))

                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            action = min(action + 1, 4)
                        elif event.key == pygame.K_a:
                            action = max(action - 1, 1)
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            menu = False
                            vegetoid_mercy = True

        if check_battle:
            screen.blit(load_enemies("vegetoid_battle"), (550, 250))
            screen.blit(load_enemies("migosp"), (850, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
            draw_text("* Вегетоид", 50, WHITE, 160, 475)
            draw_text("* Мигосп", 50, WHITE, 160, 545)

            if battle_choosen == 1:
                    screen.blit(heart_image, (100, 490))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_s:
                                battle_choosen += 1
                            elif (event.key == pygame.K_RETURN or event.key == pygame.K_z) and vegetoid_hp > 0:
                                check_battle = False
                                battle_with_vegetoid = True

            if battle_choosen == 2:
                screen.blit(heart_image, (100, 560))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_w:
                            battle_choosen -= 1
                        elif (event.key == pygame.K_RETURN or event.key == pygame.K_z) and migosp_hp > 0:
                            check_battle = False
                            battle_with_migosp = True
                            battle_choosen = 1

        # Battle mode with vegetoid
        if battle_with_vegetoid:
            event_result = None
            screen.blit(load_enemies("vegetoid_battle"), (550, 250))
            if is_migosp:
                screen.blit(load_enemies("migosp"), (850, 250))
            delta = clock.tick(60) / 1000.0

            # Update indicator pos
            if active_scale:
                indicator_pos += indicator_speed * delta

            # blinking indicator
            if blinking:
                current_time = time.time()
                if current_time - blink_start_time >= blink_duration:
                    blinking = False
                else:
                    blink_state = int((current_time - blink_start_time) * 10) % 2 == 0

            screen.blit(battle_scale, (70, 460))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            if indicator_pos >= bar_end:
                battle_with_vegetoid = False
                menu = True
                indicator_pos = bar_start

            event_result = handle_events()
            if event_result is False:
                running = False
            elif event_result:
                kill.play()
                active_scale = False
                blinking = True
                blink_start_time = time.time()
                if indicator_pos < 750:
                    b = 2.0 * (indicator_pos - bar_start) / (750 - bar_start)
                elif indicator_pos > 800:
                    b = 2.0 * (bar_end - indicator_pos) / (bar_end - 800)
                else:
                    b = 2.2
                damage = calculate_damage(current_weapon, player_atk, vegetoid_def, b)

            if active_scale:
                pygame.draw.rect(screen, WHITE, (
                    indicator_pos - indicator_width // 2, bar_y - indicator_height // 2, indicator_width,
                    indicator_height))
            elif blinking:
                vegetoid_hp -= b * 0.04647
                if damage < 10:
                    draw_text(f"{damage}", 90, RED, 590, 60)
                elif 10 <= damage < 20:
                    draw_text(f"{damage}", 90, RED, 550, 60)
                elif damage >= 20:
                    draw_text(f"{damage}", 90, RED, 560, 60)
                draw_life_bar(screen, 540, 160, 140, 20, vegetoid_hp, max_vegetoid_hp)
                if blink_state:
                    pygame.draw.rect(screen, WHITE, (
                        indicator_pos - indicator_width // 2, bar_y - indicator_height // 2, indicator_width,
                        indicator_height))
                else:
                    screen.blit(damage_sprite, (600, 280))
            else:
                if vegetoid_hp <= 0 and not is_migosp:
                    exp += 6
                    money += 1
                    current_lvl = calculate_lvl(exp)
                    player_hp, player_atk, player_def = calculate_stats(current_lvl)
                    battle_with_vegetoid = False
                    victory = True
                    typing_text = ""
                elif vegetoid_hp <= 0 and migosp_hp <= 0 and is_migosp:
                    exp += 6
                    exp += 5
                    money += 1
                    money += 2
                    current_lvl = calculate_lvl(exp)
                    player_hp, player_atk, player_def = calculate_stats(current_lvl)
                    battle_with_vegetoid = False
                    victory = True
                    typing_text = ""
                else:
                    vegetoid_end = time.time()
                    battle_with_vegetoid = False
                    vegetoid_attacking = True
                    active_scale = True
                    indicator_pos = bar_start

        if battle_with_migosp:
            event_result = None
            screen.blit(load_enemies("vegetoid_battle"), (550, 250))
            screen.blit(load_enemies("migosp"), (850, 250))
            delta = clock.tick(60) / 1000.0

            # Update indicator pos
            if active_scale:
                indicator_pos += indicator_speed * delta

            # blinking indicator
            if blinking:
                current_time = time.time()
                if current_time - blink_start_time >= blink_duration:
                    blinking = False
                else:
                    blink_state = int((current_time - blink_start_time) * 10) % 2 == 0

            screen.blit(battle_scale, (70, 460))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            if indicator_pos >= bar_end:
                battle_with_migosp = False
                menu = True
                indicator_pos = bar_start

            event_result = handle_events()
            if event_result is False:
                running = False
            elif event_result:
                kill.play()
                active_scale = False
                blinking = True
                blink_start_time = time.time()
                if indicator_pos < 750:
                    b = 2.0 * (indicator_pos - bar_start) / (750 - bar_start)
                elif indicator_pos > 800:
                    b = 2.0 * (bar_end - indicator_pos) / (bar_end - 800)
                else:
                    b = 2.2
                damage = calculate_damage(current_weapon, player_atk, migosp_def, b)

            if active_scale:
                pygame.draw.rect(screen, WHITE, (
                    indicator_pos - indicator_width // 2, bar_y - indicator_height // 2, indicator_width,
                    indicator_height))
            elif blinking:
                migosp_hp -= b * 0.084
                if damage < 10:
                    draw_text(f"{damage}", 90, RED, 890, 60)
                elif 10 <= damage < 20:
                    draw_text(f"{damage}", 90, RED, 850, 60)
                elif damage >= 20:
                    draw_text(f"{damage}", 90, RED, 860, 60)
                draw_life_bar(screen, 840, 160, 140, 20, migosp_hp, max_migosp_hp)
                if blink_state:
                    pygame.draw.rect(screen, WHITE, (
                        indicator_pos - indicator_width // 2, bar_y - indicator_height // 2, indicator_width,
                        indicator_height))
                else:
                    screen.blit(damage_sprite, (900, 280))
            else:
                if vegetoid_hp <= 0 and migosp_hp <= 0:
                    exp += 6
                    exp += 5
                    money += 1
                    money += 2
                    current_lvl = calculate_lvl(exp)
                    player_hp, player_atk, player_def = calculate_stats(current_lvl)
                    battle_with_migosp = False
                    victory = True
                    typing_text = ""
                else:
                    vegetoid_end = time.time()
                    battle_with_migosp = False
                    vegetoid_attacking = True
                    active_scale = True
                    indicator_pos = bar_start

        # vegetoid victory
        if victory:
            victory = False
            true_victory = True

        if true_victory:
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, vegetoid_defeated_mes)

            if dialogue_completed:
                fade_to_music("ruins", 1000)
                score += 1
                player_counter += 1
                true_victory = False
                menu = True
                vegetoid = False
                standard = True
                active_scale = True
                indicator_pos = bar_start
                ruins_genocide_counter += 1
                is_migosp = False
                if is_first_vegetoid:
                    vegetoid_ended1 = True
                if is_second_vegetoid:
                    vegetoid_ended2 = True

            draw_text(typing_text, 50, WHITE, 120, 475)

        if vegetoid_things:
            screen.blit(load_enemies("vegetoid_battle"), (550, 250))
            if is_migosp:
                screen.blit(load_enemies("migosp"), (850, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            if froggit_things_action == 1:
                draw_text("СТРАНИЦА 1", 50, WHITE, 1050, 620)
                if len(inventory) >= 1:
                    draw_text(f"{inventory[0]['name']}", 50, WHITE, 160, 475)
                if len(inventory) >= 2:
                    draw_text(f"{inventory[1]['name']}", 50, WHITE, 160, 535)
                if len(inventory) >= 3:
                    draw_text(f"{inventory[2]['name']}", 50, WHITE, 780, 475)
                if len(inventory) >= 4:
                    draw_text(f"{inventory[3]['name']}", 50, WHITE, 780, 535)

                if froggit_selected_thing == 1:
                    screen.blit(heart_image, (100, 490))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_s and len(inventory) >= 2:
                                froggit_selected_thing += 1
                            elif event.key == pygame.K_d and len(inventory) >= 3:
                                froggit_selected_thing += 2
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                vegetoid_things = False
                                menu = True

                if froggit_selected_thing == 2:
                    screen.blit(heart_image, (100, 550))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_w:
                                froggit_selected_thing -= 1
                            elif event.key == pygame.K_d and len(inventory) >= 4:
                                froggit_selected_thing += 2
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                vegetoid_things = False
                                menu = True

                if froggit_selected_thing == 3:
                    screen.blit(heart_image, (720, 490))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_a:
                                froggit_selected_thing -= 2
                            elif event.key == pygame.K_s and len(inventory) >= 4:
                                froggit_selected_thing += 1
                            elif event.key == pygame.K_d and len(inventory) >= 5:
                                froggit_selected_thing += 2
                                froggit_things_action = 2
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                vegetoid_things = False
                                menu = True

                if froggit_selected_thing == 4:
                    screen.blit(heart_image, (720, 550))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_w:
                                froggit_selected_thing -= 1
                            elif event.key == pygame.K_a:
                                froggit_selected_thing -= 2
                            elif event.key == pygame.K_d and len(inventory) >= 5:
                                froggit_selected_thing += 1
                                froggit_things_action = 2
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                vegetoid_things = False
                                menu = True

            if froggit_things_action == 2:
                draw_text("СТРАНИЦА 2", 50, WHITE, 1050, 620)
                if len(inventory) >= 5:
                    draw_text(f"{inventory[4]['name']}", 50, WHITE, 160, 475)
                if len(inventory) >= 6:
                    draw_text(f"{inventory[5]['name']}", 50, WHITE, 160, 535)
                if len(inventory) >= 7:
                    draw_text(f"{inventory[6]['name']}", 50, WHITE, 780, 475)
                if len(inventory) >= 8:
                    draw_text(f"{inventory[7]['name']}", 50, WHITE, 780, 535)

                if froggit_selected_thing == 5:
                    screen.blit(heart_image, (100, 490))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_s and len(inventory) >= 6:
                                froggit_selected_thing += 1
                            elif event.key == pygame.K_d and len(inventory) >= 7:
                                froggit_selected_thing += 2
                            elif event.key == pygame.K_a:
                                froggit_selected_thing -= 1
                                froggit_things_action = 1
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                vegetoid_things = False
                                menu = True

                if froggit_selected_thing == 6:
                    screen.blit(heart_image, (100, 550))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_w:
                                froggit_selected_thing -= 1
                            elif event.key == pygame.K_d and len(inventory) >= 8:
                                froggit_selected_thing += 2
                            elif event.key == pygame.K_a:
                                froggit_selected_thing -= 2
                                froggit_things_action = 1
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                vegetoid_things = False
                                menu = True

                if froggit_selected_thing == 7:
                    screen.blit(heart_image, (720, 490))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_a:
                                froggit_selected_thing -= 2
                            elif event.key == pygame.K_s and len(inventory) >= 8:
                                froggit_selected_thing += 1
                            elif event.key == pygame.K_d and len(inventory) >= 7:
                                froggit_selected_thing += 2
                                froggit_things_action = 2
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                vegetoid_things = False
                                menu = True

                if froggit_selected_thing == 8:
                    screen.blit(heart_image, (720, 550))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_w:
                                froggit_selected_thing -= 1
                            elif event.key == pygame.K_a:
                                froggit_selected_thing -= 2
                            elif event.key == pygame.K_d and len(inventory) >= 7:
                                froggit_selected_thing += 1
                                froggit_things_action = 2
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                froggit_things_action = 0
                                froggit_thing_used = True
                            elif event.key == pygame.K_BACKSPACE:
                                vegetoid_things = False
                                menu = True

            if froggit_thing_used:
                delta_time = clock.tick(60) / 1000.0

                if inventory[froggit_selected_thing - 1]["type"] == "food":
                    string = [f"{inventory[0]['name']} была съедена."]
                else:
                    string = [f"{inventory[0]['name']} было экипировано."]

                dialogue_completed = update_typing_text_with_delay(delta_time, string)

                if dialogue_completed:
                    if inventory[froggit_selected_thing - 1]["type"] == "food":
                        current_hp = min(player_hp, current_hp + inventory[froggit_selected_thing - 1]["value"])
                    elif inventory[froggit_selected_thing - 1]["type"] == "weapon":
                        current_weapon = inventory[froggit_selected_thing - 1]["value"]
                    else:
                        current_armor = inventory[froggit_selected_thing - 1]["value"]
                    remove_item_from_inventory(inventory, inventory[froggit_selected_thing - 1]["name"], 1)
                    froggit_thing_used = False
                    froggit_selected_thing = 1
                    froggit_things_action = 1
                    napstablook_things = False
                    napstablook_attacking = True
                    typing_text = ""

                draw_text(typing_text, 50, WHITE, 120, 475)

        if vegetoid_action_1:
            screen.blit(load_enemies("vegetoid_battle"), (550, 250))
            if is_migosp:
                screen.blit(load_enemies("migosp"), (850, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
            draw_text("* Вегетоид", 50, WHITE, 160, 475)
            if is_migosp:
                draw_text("* Мигосп", 50, WHITE, 160, 545)

            if not is_migosp:
                screen.blit(heart_image, (100, 490))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            vegetoid_action_1 = False
                            vegetoid_action_2 = True
                        elif event.key == pygame.K_BACKSPACE:
                            vegetoid_action_1 = False
                            menu = True
            else:
                if talking_migosp == 1:
                    screen.blit(heart_image, (100, 490))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_s:
                                talking_migosp += 1
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                vegetoid_action_1 = False
                                vegetoid_action_2 = True
                            elif event.key == pygame.K_BACKSPACE:
                                vegetoid_action_1 = False
                                menu = True

                if talking_migosp == 2:
                    screen.blit(heart_image, (100, 560))
                    for event in pygame.event.get():
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_w:
                                talking_migosp -= 1
                            elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                                vegetoid_action_1 = False
                                migosp_action = True
                                talking_migosp = 1
                            elif event.key == pygame.K_BACKSPACE:
                                vegetoid_action_1 = False
                                menu = True
                                talking_migosp = 1

        if vegetoid_action_2:
            screen.blit(load_enemies("vegetoid_battle"), (550, 250))
            if is_migosp:
                screen.blit(load_enemies("migosp"), (850, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
            draw_text("* Проверить", 50, WHITE, 160, 475)
            draw_text("* Поговорить", 50, WHITE, 690, 475)
            draw_text("* Сожрать", 50, WHITE, 160, 545)
            draw_text("* Поужинать", 50, WHITE, 690, 545)

            if talking_vegetoid == 1:
                screen.blit(heart_image, (100, 490))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            talking_vegetoid += 1
                        elif event.key == pygame.K_s:
                            talking_vegetoid += 2
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            vegetoid_action_2 = False
                            check_vegetoid = True
                        elif event.key == pygame.K_BACKSPACE:
                            vegetoid_action_2 = False
                            vegetoid_action_1 = True

            if talking_vegetoid == 2:
                screen.blit(heart_image, (630, 490))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_a:
                            talking_vegetoid -= 1
                        if event.key == pygame.K_s:
                            talking_vegetoid += 2
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            vegetoid_action_2 = False
                            talk_vegetoid = True
                            talking_vegetoid = 1
                        elif event.key == pygame.K_BACKSPACE:
                            vegetoid_action_2 = False
                            vegetoid_action_1 = True

            if talking_vegetoid == 3:
                screen.blit(heart_image, (100, 560))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_w:
                            talking_vegetoid -= 2
                        elif event.key == pygame.K_d:
                            talking_vegetoid += 1
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            vegetoid_action_2 = False
                            eat_vegetoid = True
                            talking_vegetoid = 1
                        elif event.key == pygame.K_BACKSPACE:
                            vegetoid_action_2 = False
                            vegetoid_action_1 = True

            if talking_vegetoid == 4:
                screen.blit(heart_image, (630, 560))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_w:
                            talking_vegetoid -= 2
                        elif event.key == pygame.K_a:
                            talking_vegetoid -= 1
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            vegetoid_action_2 = False
                            lunch_vegetoid = True
                            talking_vegetoid = 1
                        elif event.key == pygame.K_BACKSPACE:
                            vegetoid_action_2 = False
                            vegetoid_action_1 = True

        if migosp_action:
            screen.blit(load_enemies("vegetoid_battle"), (550, 250))
            if is_migosp:
                screen.blit(load_enemies("migosp"), (850, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
            draw_text("* Проверить", 50, WHITE, 160, 475)
            draw_text("* Говорить", 50, WHITE, 690, 475)

            if talking_vegetoid == 1:
                screen.blit(heart_image, (100, 490))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_d:
                            talking_vegetoid += 1
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            migosp_action = False
                            check_migosp = True
                        elif event.key == pygame.K_BACKSPACE:
                            migosp_action = False
                            vegetoid_action_1 = True

            if talking_vegetoid == 2:
                screen.blit(heart_image, (630, 490))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_a:
                            talking_vegetoid -= 1
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_z:
                            migosp_action = False
                            talk_migosp = True
                        elif event.key == pygame.K_BACKSPACE:
                            migosp_action = False
                            vegetoid_action_1 = True

        if check_vegetoid:
            screen.blit(load_enemies("vegetoid_battle"), (550, 250))
            if is_migosp:
                screen.blit(load_enemies("migosp"), (850, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, vegetoid_mes_check)

            if dialogue_completed:
                froggit_end = time.time()
                check_vegetoid = False
                vegetoid_attacking = True

            draw_text(typing_text, 50, WHITE, 120, 475)

        if talk_vegetoid:
            screen.blit(load_enemies("vegetoid_battle"), (550, 250))
            if is_migosp:
                screen.blit(load_enemies("migosp"), (850, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, ["Растения не говорят, чучело"])

            if dialogue_completed:
                talk_vegetoid = False
                vegetoid_attacking = True

            draw_text(typing_text, 50, WHITE, 120, 475)

        if eat_vegetoid:
            screen.blit(load_enemies("vegetoid_battle"), (550, 250))
            if is_migosp:
                screen.blit(load_enemies("migosp"), (850, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, ["Вы попытались съесть вегетоида,\nно он ещё недостаточно слаб."])

            if dialogue_completed:
                eat_vegetoid = False
                vegetoid_attacking = True
                vegetoid_ate = True

            draw_text(typing_text, 50, WHITE, 120, 475)

        if lunch_vegetoid:
            screen.blit(load_enemies("vegetoid_battle"), (550, 250))
            if is_migosp:
                screen.blit(load_enemies("migosp"), (850, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, ["Ешь свою зелень"])
            screen.blit(dialogue_cloud, (680, 250))

            if dialogue_completed:
                vegetoid_attacking = True
                lunch_vegetoid = False
                vegetoid_is_green = True

            draw_text(typing_text, 26, BLACK, 750, 265)

        if talk_migosp:
            screen.blit(load_enemies("vegetoid_battle"), (550, 250))
            if is_migosp:
                screen.blit(load_enemies("migosp"), (850, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, ["МНЕ ВСЁ РАВНО."])

            if dialogue_completed:
                talk_migosp = False
                vegetoid_attacking = True

            draw_text(typing_text, 50, WHITE, 120, 475)

        if check_migosp:
            screen.blit(load_enemies("vegetoid_battle"), (550, 250))
            if is_migosp:
                screen.blit(load_enemies("migosp"), (850, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, migosp_mes_check)

            if dialogue_completed:
                check_migosp = False
                vegetoid_attacking = True

            draw_text(typing_text, 50, WHITE, 120, 475)

        if vegetoid_mercy:
            screen.blit(load_enemies("vegetoid_battle"), (550, 250))
            if is_migosp:
                screen.blit(load_enemies("migosp"), (850, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)
            if (vegetoid_green_ate or vegetoid_ate) and yellow_text and (migosp_attack == 2 or not is_migosp):
                draw_text("* Пощадить", 50, YELLOW, 160, 475)
            elif (vegetoid_green_ate or vegetoid_ate) and pink_text and (migosp_attack == 2 or not is_migosp):
                draw_text("* Пощадить", 50, PINK, 160, 475)
            else:
                draw_text("* Пощадить", 50, WHITE, 160, 475)

            if mercy_napstablook_action == 1:
                screen.blit(heart_image, (100, 490))
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if (event.key == pygame.K_RETURN or event.key == pygame.K_z) and (vegetoid_green_ate or vegetoid_ate) and (migosp_attack == 2 or not is_migosp):
                            vegetoid_mercy = False
                            done_mercy = True
                            typing_text = ""
                        elif event.key == pygame.K_BACKSPACE:
                            vegetoid_mercy = False
                            menu = True

        if vegetoid_attacking:
            screen.blit(load_enemies("vegetoid_battle"), (550, 250))
            if is_migosp:
                screen.blit(load_enemies("migosp"), (850, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            if not attack_chosen:
                vegetoid_attack = random.choice([1, 2])
                if is_migosp:
                    if vegetoid_hp <= 0:
                        migosp_attack = 2
                    else:
                        migosp_attack = 1
                else:
                    migosp_attack = 0
                attack_chosen = True

            migosp_block_up = False
            migosp_block_down = False
            migosp_block_left = False
            migosp_block_right = False

            if migosp_attack == 1 and vegetoid_attacking:
                current_time = pygame.time.get_ticks()
                
                if current_time - migosp_sprite_timer > 200:
                    migosp_current_sprite_index = 1 - migosp_current_sprite_index
                    migosp_sprite_timer = current_time
                
                if not migosp_attack_active:
                    migosp_attack_active = True
                    migosp_attack_timer = current_time
                    migosp_barriers.clear()
                    migosp_attack_spawn_timer = current_time
                    
                    for _ in range(random.randint(3, 5)):
                        if vegetoid_attack == 1:
                            barrier_x = random.randint(590, 920)
                        else:
                            barrier_x = random.randint(655, 855)
                        barrier_y = random.randint(300, 600)
                        migosp_barriers.append({
                            "x": barrier_x,
                            "y": barrier_y,
                            "speed_x": random.uniform(-4.0, 4.0),
                            "speed_y": random.uniform(-4.0, 4.0),
                        })
                
                if migosp_attack_active:
                    elapsed_time = current_time - migosp_attack_timer
                    
                    if current_time - migosp_attack_spawn_timer > migosp_attack_intensity:
                        if vegetoid_attack == 1:
                            min_x, max_x = 590, 920
                        else:
                            min_x, max_x = 655, 855
                        min_y, max_y = 300, 600
                        
                        for barrier in migosp_barriers:
                            barrier["x"] += barrier["speed_x"]
                            barrier["y"] += barrier["speed_y"]
                            
                            if barrier["x"] < min_x:
                                barrier["x"] = min_x
                                barrier["speed_x"] = abs(barrier["speed_x"])
                            elif barrier["x"] > max_x:
                                barrier["x"] = max_x
                                barrier["speed_x"] = -abs(barrier["speed_x"])
                            
                            if barrier["y"] < min_y:
                                barrier["y"] = min_y
                                barrier["speed_y"] = abs(barrier["speed_y"])
                            elif barrier["y"] > max_y:
                                barrier["y"] = max_y
                                barrier["speed_y"] = -abs(barrier["speed_y"])
                        
                        if len(migosp_barriers) < 8 and random.random() < 0.3:
                            migosp_barriers.append({
                                "x": random.randint(min_x, max_x),
                                "y": random.randint(min_y, max_y),
                                "speed_x": random.uniform(-2.0, 2.0),
                                "speed_y": random.uniform(-2.0, 2.0),
                            })
                        
                        migosp_attack_spawn_timer = current_time
                    
                    if migosp_current_sprite_index == 0:
                        migosp_sprite = migosp_atk_1
                    else:
                        migosp_sprite = migosp_atk_2
                    
                    for barrier in migosp_barriers:
                        rect = migosp_sprite.get_rect(center=(barrier["x"], barrier["y"]))
                        screen.blit(migosp_sprite, rect.topleft)
                        
                        barrier_zone = rect.inflate(40, 40)
                        heart_rect = pygame.Rect(heart_pos[0], heart_pos[1],
                                                heart_image.get_width(), heart_image.get_height())
                        
                        if barrier_zone.colliderect(heart_rect):
                            dx = barrier["x"] - heart_pos[0]
                            dy = barrier["y"] - heart_pos[1]
                            
                            if abs(dx) > abs(dy):
                                if dx < 0:
                                    migosp_block_right = True
                                else:
                                    migosp_block_left = True
                            else:
                                if dy < 0:
                                    migosp_block_down = True
                                else:
                                    migosp_block_up = True
                    
                    if elapsed_time >= migosp_attack_duration:
                        migosp_attack_active = False
                        migosp_barriers.clear()
                        migosp_attack = 0

            if migosp_attack == 2 and vegetoid_attacking:
                current_time = pygame.time.get_ticks()
                
                if current_time - migosp_sprite_timer > 200:
                    migosp_current_sprite_index = 1 - migosp_current_sprite_index
                    migosp_sprite_timer = current_time
                
                if not migosp_attack_active:
                    migosp_attack_active = True
                    migosp_attack_timer = current_time
                    migosp_barriers.clear()
                    
                    static_positions = [
                        (760, 670)
                    ]
                    
                    selected_positions = random.sample(static_positions, min(random.randint(3, 5), len(static_positions)))
                    
                    for pos in selected_positions:
                        migosp_barriers.append({
                            "x": pos[0],
                            "y": pos[1],
                            "is_static": True,
                            "last_damage_time": 0,
                        })
                
                if migosp_attack_active:
                    elapsed_time = current_time - migosp_attack_timer
                    
                    if migosp_current_sprite_index == 0:
                        migosp_sprite = dancing_migosp_1
                    else:
                        migosp_sprite = dancing_migosp_2
                    
                    for barrier in migosp_barriers:
                        rect = migosp_sprite.get_rect(center=(barrier["x"], barrier["y"]))
                        screen.blit(migosp_sprite, rect.topleft)
                        
                        heart_rect = pygame.Rect(heart_pos[0], heart_pos[1],
                                                heart_image.get_width(), heart_image.get_height())
                        
                        if rect.colliderect(heart_rect):
                            if current_time - barrier.get("last_damage_time", 0) > 500:
                                current_hp = max(0, current_hp - 5)
                                barrier["last_damage_time"] = current_time
                                
                                if current_hp == 0:
                                    vegetoid_attacking = False
                                    fade_to_music("ruins", 1000)
                                    vegetoid = False
                                    standard = True
                                    all_collide = False
                                    wave_active = True
                                    attack_chosen = False
                                    migosp_attack_active = False
                                    migosp_barriers.clear()
                                    break
                    
                    if elapsed_time >= migosp_attack_duration:
                        vegetoid_attacking = False
                        menu = True
                        all_collide = False
                        wave_active = True
                        attack_chosen = False
                        action = 1
                        obstacles.clear()

            if vegetoid_attack == 1:
                if keys[pygame.K_a] and heart_pos[0] > 590 and not migosp_block_left:
                    heart_pos[0] -= heart_speed
                if keys[pygame.K_d] and heart_pos[0] < 920 and not migosp_block_right:
                    heart_pos[0] += heart_speed
                if keys[pygame.K_w] and heart_pos[1] > 470 and not migosp_block_up:
                    heart_pos[1] -= heart_speed
                if keys[pygame.K_s] and heart_pos[1] < 670 and not migosp_block_down:
                    heart_pos[1] += heart_speed
            else:
                if keys[pygame.K_a] and heart_pos[0] > 655 and not migosp_block_left:
                    heart_pos[0] -= heart_speed
                if keys[pygame.K_d] and heart_pos[0] < 855 and not migosp_block_right:
                    heart_pos[0] += heart_speed
                if keys[pygame.K_w] and heart_pos[1] > 470 and not migosp_block_up:
                    heart_pos[1] -= heart_speed
                if keys[pygame.K_s] and heart_pos[1] < 670 and not migosp_block_down:
                    heart_pos[1] += heart_speed

            if vegetoid_hp > 0:
                if vegetoid_attack == 1 and wave_active:
                    obstacles.clear()
                    vegetoid_attack_1_timer = pygame.time.get_ticks()
                    vegetoid_attack_1_duration = 10000
                    vegetoid_attack_1_spawn_timer = pygame.time.get_ticks()
                    vegetoid_green_spawned = False
                    wave_active = False

                if vegetoid_attack == 1 and not wave_active:
                    current_time = pygame.time.get_ticks()
                    elapsed_time = current_time - vegetoid_attack_1_timer

                    vegetoid_attack_1_intensity = 400

                    if current_time - vegetoid_attack_1_spawn_timer > vegetoid_attack_1_intensity:
                        for _ in range(1):
                            start_x = random.randint(590, 920)
                            start_y = 470

                            is_green = False
                            if vegetoid_is_green and not vegetoid_green_spawned:
                                is_green = True
                                vegetoid_green_spawned = True

                            if is_green:
                                attack_image = veg_green_atk
                            else:
                                attack_image = random.choice([veg_atk_1, veg_atk_2, veg_atk_3])
                            
                            obstacles.append({
                                "x": start_x,
                                "y": start_y,
                                "speed_y": random.uniform(3.0, 5.0),
                                "image": attack_image,
                                "is_green": is_green,
                                "last_toggle": current_time,
                            })
                        vegetoid_attack_1_spawn_timer = current_time

                    for obs in obstacles[:]:
                        current_time_check = pygame.time.get_ticks()

                        if current_time_check - obs["last_toggle"] > 100:
                            obs["last_toggle"] = current_time_check

                        obs["y"] += obs["speed_y"]

                        if obs["y"] >= 670:
                            obstacles.remove(obs)
                            continue

                        if obs["y"] >= SCREEN_HEIGHT + 100:
                            obstacles.remove(obs)
                            continue

                        rect = obs["image"].get_rect(center=(obs["x"], obs["y"]))
                        screen.blit(obs["image"], rect.topleft)

                        heart_rect = pygame.Rect(heart_pos[0], heart_pos[1],
                                                heart_image.get_width(), heart_image.get_height())
                        if rect.colliderect(heart_rect):
                            if obs.get("is_green", False):
                                current_hp = min(current_hp + 2, player_hp)
                                vegetoid_green_ate = True
                            else:
                                current_hp = max(0, current_hp - vegetoid_atk)
                            obstacles.remove(obs)
                            continue

                    if current_hp == 0:
                        vegetoid_attacking = False
                        fade_to_music("ruins", 1000)
                        vegetoid = False
                        standard = True
                        all_collide = False
                        wave_active = True
                        attack_chosen = False

                    if elapsed_time >= vegetoid_attack_1_duration:
                        vegetoid_attacking = False
                        menu = True
                        all_collide = False
                        wave_active = True
                        attack_chosen = False
                        action = 1
                        obstacles.clear()

                if vegetoid_attack == 2 and wave_active:
                    obstacles.clear()
                    vegetoid_attack_2_timer = pygame.time.get_ticks()
                    vegetoid_attack_2_duration = 10000
                    vegetoid_attack_2_spawn_timer = pygame.time.get_ticks()
                    vegetoid_green_spawned = False
                    wave_active = False

                if vegetoid_attack == 2 and not wave_active:
                    current_time = pygame.time.get_ticks()
                    elapsed_time = current_time - vegetoid_attack_2_timer

                    vegetoid_attack_2_intensity = 2000

                    if current_time - vegetoid_attack_2_spawn_timer > vegetoid_attack_2_intensity:
                        start_x = random.randint(655, 855)
                        start_y = 470

                        is_green = False
                        if vegetoid_is_green and not vegetoid_green_spawned:
                            is_green = True
                            vegetoid_green_spawned = True
                        
                        if is_green:
                            attack_image = veg_green_atk
                        else:
                            attack_image = random.choice([veg_atk_1, veg_atk_2, veg_atk_3])
                        
                        fall_speed = random.uniform(3.0, 6.0)
                        
                        obstacles.append({
                            "type": "bouncing",
                            "x": start_x,
                            "y": start_y,
                            "image": attack_image,
                            "is_green": is_green,
                            "phase": "falling",
                            "speed_y": fall_speed,
                            "bounce_speed_x": random.uniform(-4.0, 4.0),
                            "bounce_speed_y": random.uniform(-5.0, -3.0),
                            "gravity": 0.1,
                            "bounce_start_x": 0,
                            "bounce_start_y": 0,
                        })
                        vegetoid_attack_2_spawn_timer = current_time

                    for obs in obstacles[:]:
                        if obs["phase"] == "falling":
                            obs["y"] += obs["speed_y"]
                            
                            if obs["y"] >= 670:
                                obs["y"] = 670
                                obs["phase"] = "bouncing"
                                obs["bounce_start_x"] = obs["x"]
                                obs["bounce_start_y"] = obs["y"]
                                obs["time"] = 0
                        
                        elif obs["phase"] == "bouncing":
                            if "time" not in obs:
                                obs["time"] = 0
                            obs["time"] += 1
                            
                            obs["y"] = (obs["bounce_start_y"] + 
                                    obs["bounce_speed_y"] * obs["time"] + 
                                    0.5 * obs["gravity"] * (obs["time"] ** 2))
                            
                            obs["x"] += obs["bounce_speed_x"]
                            
                            if obs["y"] >= 670:
                                obs["y"] *= 0.6
                                obs["bounce_speed_y"] = obs["bounce_speed_y"] * 0.7
                                obs["bounce_speed_x"] = obs["bounce_speed_x"] * 0.9
                                obs["bounce_start_y"] = obs["y"]
                                obs["bounce_start_x"] = obs["x"]
                                obs["time"] = 0
                                
                                if abs(obs["bounce_speed_y"]) < 0.1:
                                    obstacles.remove(obs)
                                    continue

                            if obs["x"] > 855 or obs["x"] < 655:
                                obs["bounce_speed_x"] = -obs["bounce_speed_x"]
                            
                            if obs["x"] < -100 or obs["x"] > SCREEN_WIDTH + 100:
                                obstacles.remove(obs)
                                continue
                            
                            if obs["y"] < -100:
                                obstacles.remove(obs)
                                continue
                        
                        rect = obs["image"].get_rect(center=(obs["x"], obs["y"]))
                        screen.blit(obs["image"], rect.topleft)
                        
                        heart_rect = pygame.Rect(heart_pos[0], heart_pos[1],
                                                heart_image.get_width(), heart_image.get_height())
                        if rect.colliderect(heart_rect):
                            if obs.get("is_green", False):
                                current_hp = min(current_hp + 2, player_hp)
                                vegetoid_green_ate = True
                            else:
                                current_hp = max(0, current_hp - vegetoid_atk)
                            obstacles.remove(obs)
                            continue

                    if current_hp == 0:
                        vegetoid_attacking = False
                        fade_to_music("ruins", 1000)
                        vegetoid = False
                        standard = True
                        all_collide = False
                        wave_active = True
                        attack_chosen = False
                        obstacles.clear()

                    if elapsed_time >= vegetoid_attack_2_duration:
                        vegetoid_attacking = False
                        menu = True
                        all_collide = False
                        wave_active = True
                        attack_chosen = False
                        action = 1
                        obstacles.clear()

            # Draw the soul
            screen.blit(heart_image, heart_pos)

        if done_mercy:
            screen.blit(load_enemies("vegetoid_battle"), (550, 250))
            if is_migosp:
                screen.blit(load_enemies("migosp"), (850, 250))
            pygame.draw.rect(screen, ORANGE, (60, 760, 250, 80), 6)
            pygame.draw.rect(screen, ORANGE, (445, 760, 280, 80), 6)
            pygame.draw.rect(screen, ORANGE, (860, 760, 220, 80), 6)
            pygame.draw.rect(screen, ORANGE, (1220, 760, 280, 80), 6)
            draw_text("БИТВА", 56, ORANGE, 130, 768)
            draw_text("ДЕЙСТВ", 56, ORANGE, 515, 768)
            draw_text("ВЕЩИ", 56, ORANGE, 930, 768)
            draw_text("ПОЩАДА", 56, ORANGE, 1290, 768)

            delta_time = clock.tick(60) / 1000.0
            dialogue_completed = update_typing_text_with_delay(delta_time, vegetoid_mes_mercy)

            if dialogue_completed:
                done_mercy = False
                menu = True
                vegetoid = False
                standard = True
                is_migosp = False
                if is_first_vegetoid:
                    vegetoid_ended1 = True
                if is_second_vegetoid:
                    vegetoid_ended2 = True
                fade_to_music("ruins", 1000)
                ruins_pacifist_counter += 1

            draw_text(typing_text, 50, WHITE, 120, 475)

    # Battle with Toriel
    if toriel_boss:
        events = pygame.event.get()
        delta = clock.tick(60) / 1000.0
        for event in events:
            if event.type == pygame.QUIT:
                running = False
        pressed = [e.key for e in events if e.type == pygame.KEYDOWN]
        key = pressed[0] if pressed else None
        confirm = key in (pygame.K_RETURN, pygame.K_z)
        back = key == pygame.K_BACKSPACE

        if tb.state != tb.prev_state:
            typing_text = ""
            tb.prev_state = tb.state

        fade_to_music("anticipation", 1000)
        screen.fill(BLACK)

        if tb.state in ("intro", "attack"):
            pygame.draw.rect(screen, WHITE, tb.box, 8)
        else:
            pygame.draw.rect(screen, WHITE, (60, 450, 1440, 255), 10)
        for r in TB_DECOR_RECTS:
            pygame.draw.rect(screen, DARK_GREEN, r, 2)

        draw_text(name, 35, WHITE, 50, 710)
        draw_text(f"lvl {current_lvl}", 35, WHITE, 330, 710)
        draw_text("HP", 35, WHITE, 600, 710)
        draw_life_bar(screen, 660, 715, 50, 30, current_hp, player_hp)
        draw_text(f"{current_hp:02d} / {player_hp}", 35, WHITE, 735, 710)

        screen.blit(load_enemies("toriel_boss"), TORIEL_POS)
        draw_battle_buttons(tb.action if tb.state == "menu" else 0)

        if tb.state == "menu":
            draw_text(tb.menu_text, 50, WHITE, 120, 475)
            if key == pygame.K_d:
                tb.action = min(tb.action + 1, 4)
            elif key == pygame.K_a:
                tb.action = max(tb.action - 1, 1)
            elif confirm:
                tb.state = {1: "fight", 2: "act_target", 3: "items", 4: "mercy_menu"}[tb.action]
                if tb.state == "fight":
                    active_scale = True
                    blinking = False
                    indicator_pos = bar_start
                elif tb.state == "items":
                    tb.item_idx = 0
                elif tb.state == "mercy_menu":
                    tb.mercy_sel = 0

        elif tb.state == "fight":
            screen.blit(battle_scale, (70, 460))
            if active_scale:
                indicator_pos += indicator_speed * delta
                if confirm:
                    kill.play()
                    active_scale = False
                    blinking = True
                    blink_start_time = time.time()
                    if ruins_genocide_counter == TB_GENOCIDE_VALUE:   
                        tb.dmg, tb.death_route = 999999, "genocide"
                    elif tb.mercy_count >= TB_STOP_ATTACK_AT:        
                        tb.dmg, tb.death_route = 999999, "betrayal"
                    else:
                        tb.death_route = "kill"
                        if toriel_boss_hp <= max_toriel_boss_hp * TB_FINISH_RATIO:
                            tb.dmg = int(toriel_boss_hp)
                        else:
                            if indicator_pos < 750:
                                b = 2.0 * (indicator_pos - bar_start) / (750 - bar_start)
                            elif indicator_pos > 800:
                                b = 2.0 * (bar_end - indicator_pos) / (bar_end - 800)
                            else:
                                b = 2.2
                            tb.dmg = calculate_damage(current_weapon, player_atk, toriel_boss_def, b)
                    toriel_boss_hp = max(0, toriel_boss_hp - tb.dmg)
                elif indicator_pos >= bar_end:
                    tb.spare_attempt()    
                else:
                    pygame.draw.rect(screen, WHITE, (
                        indicator_pos - indicator_width // 2, bar_y - indicator_height // 2,
                        indicator_width, indicator_height))
            elif blinking:
                elapsed = time.time() - blink_start_time
                if elapsed >= blink_duration:
                    blinking = False
                else:
                    blink_state = int(elapsed * 10) % 2 == 0
                    draw_text(f"{tb.dmg}", 90, RED, 790 - 25 * len(str(tb.dmg)), 60)
                    draw_life_bar(screen, 720, 160, 140, 20, toriel_boss_hp, max_toriel_boss_hp)
                    if blink_state:
                        pygame.draw.rect(screen, WHITE, (
                            indicator_pos - indicator_width // 2, bar_y - indicator_height // 2,
                            indicator_width, indicator_height))
                    else:
                        screen.blit(damage_sprite, (770, 200))
            else:
                if toriel_boss_hp <= 0:
                    exp += TB_EXP_REWARD
                    money += TB_GOLD_REWARD
                    current_lvl = calculate_lvl(exp)
                    player_hp, player_atk, player_def = calculate_stats(current_lvl)
                    tb.state = "victory"
                else:
                    tb.begin_enemy_turn(None)

        elif tb.state == "act_target":
            draw_text("* Ториэль", 50, WHITE, 160, 475)
            screen.blit(heart_image, (100, 490))
            if confirm:
                tb.state = "act_menu"
            elif back:
                tb.state = "menu"

        elif tb.state == "act_menu":
            for i, (label, tx, ty, hx, hy) in enumerate(TB_ACT_ITEMS, start=1):
                draw_text(label, 50, WHITE, tx, ty)
                if i == tb.act_idx:
                    screen.blit(heart_image, (hx, hy))
            if key == pygame.K_d:
                tb.act_idx = min(tb.act_idx + 1, 2)
            elif key == pygame.K_a:
                tb.act_idx = max(tb.act_idx - 1, 1)
            elif confirm:
                tb.act_kind = TB_ACT_KINDS[tb.act_idx]
                tb.state = "act_text"
            elif back:
                tb.state = "act_target"

        elif tb.state == "act_text":
            if tb.act_kind == "check":
                msg = TB_CHECK_TEXT
            elif ruins_genocide_counter == TB_GENOCIDE_VALUE:
                msg = TB_TALK_GENOCIDE
            else:
                msg = TB_TALK_LINES[min(tb.talk_count, len(TB_TALK_LINES) - 1)]
            dialogue_completed = update_typing_text_with_delay(delta, [msg])
            draw_text(typing_text, 50, WHITE, 120, 475)
            if dialogue_completed:
                if tb.act_kind == "talk":
                    tb.talk_count += 1
                tb.begin_enemy_turn(None)

        elif tb.state == "items":
            inv = inventory
            page = tb.item_idx // 4
            for i in range(page * 4, min(page * 4 + 4, len(inv))):
                col, row = (i % 4) // 2, (i % 4) % 2
                draw_text(f"{inv[i]['name']}", 50, WHITE, 160 + 620 * col, 475 + 60 * row)
            draw_text(f"СТРАНИЦА {page + 1}", 50, WHITE, 1050, 620)
            if back:
                tb.state = "menu"
            elif inv:
                idx = tb.item_idx
                col, row = (idx % 4) // 2, (idx % 4) % 2
                screen.blit(heart_image, (100 + 620 * col, 490 + 60 * row))
                if key == pygame.K_s and row == 0 and idx + 1 < len(inv):
                    tb.item_idx += 1
                elif key == pygame.K_w and row == 1:
                    tb.item_idx -= 1
                elif key == pygame.K_d:
                    if col == 0 and idx + 2 < len(inv):
                        tb.item_idx += 2
                    elif col == 1 and (page + 1) * 4 + row < len(inv):
                        tb.item_idx = (page + 1) * 4 + row
                elif key == pygame.K_a:
                    if col == 1:
                        tb.item_idx -= 2
                    elif page > 0:
                        tb.item_idx = (page - 1) * 4 + 2 + row
                elif confirm:
                    tb.item = inv[idx]
                    tb.state = "item_used"

        elif tb.state == "item_used":
            it = tb.item
            msg = [f"{it['name']} была съедена."] if it["type"] == "food" else [f"{it['name']} было экипировано."]
            dialogue_completed = update_typing_text_with_delay(delta, msg)
            draw_text(typing_text, 50, WHITE, 120, 475)
            if dialogue_completed:
                if it["type"] == "food":
                    current_hp = min(player_hp, current_hp + it["value"])
                elif it["type"] == "weapon":
                    current_weapon = it["value"]
                else:
                    current_armor = it["value"]
                remove_item_from_inventory(inventory, it["name"], 1)
                tb.item_idx = 0
                tb.begin_enemy_turn(None)

        elif tb.state == "mercy_menu":
            options = ["* Пощадить"] + (["* Сбежать"] if tb.mercy_count < TB_STOP_ATTACK_AT else [])
            for i, label in enumerate(options):
                draw_text(label, 50, WHITE, 160, 475 + 60 * i)
            screen.blit(heart_image, (100, 490 + 60 * tb.mercy_sel))
            if key == pygame.K_s:
                tb.mercy_sel = min(tb.mercy_sel + 1, len(options) - 1)
            elif key == pygame.K_w:
                tb.mercy_sel = max(tb.mercy_sel - 1, 0)
            elif confirm:
                if tb.mercy_sel == 0:
                    tb.spare_attempt()
                else:
                    blink_start_time = time.time()
                    tb.state = "run_away"
            elif back:
                tb.state = "menu"

        elif tb.state == "run_away":
            draw_text("* Удалось сбежать...", 50, WHITE, 160, 475)
            blink_state = int((time.time() - blink_start_time) * 4) % 2 == 0
            screen.blit(soul_run_1 if blink_state else soul_run_2, (soul_run_start_pos_x, soul_run_start_pos_y))
            if soul_run_start_pos_x > -50:
                soul_run_start_pos_x -= 1
            else:
                toriel_boss = False
                toriel_boss_fled = True      
                fade_to_music("ruins", 1000)
                standard = True
                player_map_y += 200
                toriel_current_point -= 2
                soul_run_start_pos_x = 100

        elif tb.state == "mercy_done":    
            screen.blit(dialogue_cloud_toriel, (900, 80))
            dialogue_completed = update_typing_text_with_delay(delta, TB_MERCY_END)
            draw_text(typing_text, 26, BLACK, 970, 95)
            if dialogue_completed:
                toriel_boss = False
                standard = True
                toriel_boss_dead = True
                fade_to_music("ruins", 1000)
                ruins_pacifist_counter += 1
                toriel_current_point += 1

        elif tb.state == "intro":
            if tb.cloud:
                screen.blit(dialogue_cloud_toriel, (900, 80))
                done = update_typing_text_without_delay(delta, tb.cloud)
                draw_text(typing_text, 26, BLACK, 970, 95)
            else:
                done = True
            screen.blit(heart_image, heart_pos)
            if done:
                tb.start_attack(current_hp)

        elif tb.state == "attack":
            hw, hh = heart_image.get_size()
            keys = pygame.key.get_pressed()
            if keys[pygame.K_a]:
                heart_pos[0] -= heart_speed
            if keys[pygame.K_d]:
                heart_pos[0] += heart_speed
            if keys[pygame.K_w]:
                heart_pos[1] -= heart_speed
            if keys[pygame.K_s]:
                heart_pos[1] += heart_speed
            heart_pos[0] = tb_clamp(heart_pos[0], tb.box.left + 10, tb.box.right - 10 - hw)
            heart_pos[1] = tb_clamp(heart_pos[1], tb.box.top + 10, tb.box.bottom - 10 - hh)

            heart_rect = pygame.Rect(heart_pos[0] + 8, heart_pos[1] + 8, hw - 16, hh - 16)
            tb.invuln = max(0.0, tb.invuln - delta)
            tb.attack.update(delta, heart_rect)

            dmg = tb.attack.damage_at(heart_rect)
            if dmg and tb.invuln <= 0:
                current_hp = max(0, current_hp - dmg)
                tb.invuln = 1.0

            screen.set_clip(pygame.Rect(tb.box.left, tb.box.top - TB_SPAWN_LEAD - 20,
                                        tb.box.width, tb.box.height + TB_SPAWN_LEAD + 20))
            tb.attack.draw(screen)
            screen.set_clip(None)

            if tb.invuln <= 0 or int(tb.invuln * 12) % 2 == 0:
                screen.blit(heart_image, heart_pos)

            if tb.attack.finished and current_hp > 0:
                tb.end_attack()

        elif tb.state == "victory":
            screen.blit(dialogue_cloud_toriel, (900, 80))
            dialogue_completed = update_typing_text_with_delay(delta, TB_DEATH_LINES[tb.death_route])
            draw_text(typing_text, 26, BLACK, 970, 95)
            if dialogue_completed:
                fade_to_music("ruins", 1000)
                score += 1
                player_counter += 1
                toriel_boss_dead = True
                toriel_boss = False
                standard = True
                active_scale = True
                indicator_pos = bar_start
                toriel_current_point += 1

        if toriel_boss and current_hp <= 0:
            fade_to_music("ruins", 1000)
            toriel_boss = False
            standard = True
            tb.reset()

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
