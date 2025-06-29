import json
import math
import time
import random
import ctypes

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
    pygame.Rect(5980, -5200, 200, 1)
]

# Teleportation areas
teleports = {
    "flowey": pygame.Rect(2960, 194, 220, 140),
    "ruins": pygame.Rect(3000, -1212, 140, 100),
    "ruins2": pygame.Rect(3020, -2850, 100, 20),
    "ruins3": pygame.Rect(2920, -4100, 100, 20),
    "ruins4": pygame.Rect(5000, -4940, 50, 100),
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
    "dummy": "music/dummy.mp3",
}

# Game states
running = True
standard = True
choosing_action = False
battle_with_flowey = False
is_teleporting = False
save = False
dummy = False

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
toriel_battle_pos_x, toriel_battle_pos_y = 1600, 80
toriel_fire = pygame.image.load("images/toriel_fire.png").convert_alpha()
toriel_fire_x, toriel_fire_y = 1200, 250
damage_sprite = pygame.image.load("images/damage_sprite.png").convert_alpha()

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
dummy_pos = (6380, -5100)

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
victory_start_time = None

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

# Weapons
current_weapon = 0
stick = 0

# Armor
current_armor = 0
patch = 0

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
    {"x": 6255, "y": -6000, "wait": True, "tp": False, "dialog": False, "mes": ""},
]
toriel_speed = 5
toriel_animation_timer = 0
toriel_animation_speed = 0.2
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
def save_game(player_xx, player_yy, current_score, current_mercy, current_music, current_exp, savee,
              filename="save.json"):
    data = {
        "player_x": player_xx,
        "player_y": player_yy,
        "score": current_score,
        "mercy": current_mercy,
        "music": current_music,
        "exp": current_exp,
        "save": savee,
    }
    with open(filename, "w", encoding='utf-8') as file:
        json.dump(data, file, ensure_ascii=False)


# Load game settings function
def load_game(filename="save.json"):
    try:
        with open(filename, "r", encoding='utf-8') as file:
            data = json.load(file)
        return data["player_x"], data["player_y"], data["score"], data["mercy"], data["music"], data["exp"], data[
            "save"]
    except (FileNotFoundError, json.JSONDecodeError):
        return 620, 350, 0, 0, None, 0, "ПУСТО"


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
    r = random.random() * 2
    return round((weapon_atk + lvl_atk - monster_def + r) * bb)


def calculate_stats(cur_lvl):
    hp = 16 + (4 * cur_lvl)
    atk = - 2 + (2 * cur_lvl)
    df = math.floor((cur_lvl - 1) / 4)
    return hp, atk, df


def calculate_lvl(ex):
    if ex >= 99999:
        return 20
    if ex >= 50000:
        return 19
    if ex >= 33000:
        return 18
    if ex >= 25000:
        return 17
    if ex >= 17000:
        return 16
    if ex >= 10000:
        return 15
    if ex >= 5000:
        return 14
    if ex >= 3500:
        return 13
    if ex >= 2500:
        return 12
    if ex >= 1700:
        return 11
    if ex >= 1200:
        return 10
    if ex >= 800:
        return 9
    if ex >= 500:
        return 8
    if ex >= 300:
        return 7
    if ex >= 200:
        return 6
    if ex >= 120:
        return 5
    if ex >= 70:
        return 4
    if ex >= 30:
        return 3
    if ex >= 10:
        return 2
    if ex >= 0:
        return 1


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
    speed_multiplier = 100 if keysss[pygame.K_c] else 1

    if not is_waiting:
        typing_timer += delta_wait_time * speed_multiplier
        if typing_timer >= typing_speed:
            typing_timer = 0
            if typing_progress < len(mes[current_message_index]):
                if keys[pygame.K_c] and typing_progress > 0:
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
        message_cooldown -= delta_wait_time * (4 if keysss[pygame.K_c] else 1)
        if message_cooldown <= 0:
            if current_message_index < len(mes) - 1:
                current_message_index += 1
                typing_text = ""
                typing_progress = 0
                is_waiting = False
            else:
                if time.time() - talk_start_time >= final_message_delay or keysss[pygame.K_c]:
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
    speed_multiplier = 100 if keysss[pygame.K_c] else 1

    if not is_waiting:
        typing_timer += delta_wait_time * speed_multiplier
        if typing_timer >= typing_speed:
            typing_timer = 0
            if typing_progress < len(mes[current_message_index]):
                if keys[pygame.K_c] and typing_progress > 0:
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
        message_cooldown -= delta_wait_time * (4 if keysss[pygame.K_c] else 1)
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


# Define Toriel direction function
def get_toriel_direction(current_x, current_y, target_x, target_y):
    dx = target_x - current_x
    dy = target_y - current_y

    if abs(dx) > abs(dy):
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


# Loading game settings from the JSON file
player_map_x, player_map_y, score, mercy, current_track, exp, current_save = load_game("save.json")
toriel_current_point, toriel_state, toriel_visible, toriel_direction, toriel_message_index, toriel_x, toriel_y, toriel_animation_frame, toriel_mes_index, current_mes_var = load_toriel_state()
previous_save = current_save
if current_track is not None:
    play_music(current_track)
current_lvl = calculate_lvl(exp)
player_hp, player_atk, player_def = calculate_stats(current_lvl)
current_hp = player_hp
if player_map_x >= 5740:
    tumbler1 = True
    tumbler2 = True

while running:
    current_time = pygame.time.get_ticks()
    delta_time = (current_time - animation_data['last_update']) / 1000.0
    animation_data['last_update'] = current_time

    # Быстрая обработка событий
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    new_map_x, new_map_y = player_map_x, player_map_y
    if keys[pygame.K_ESCAPE]:
        running = False

    # Standard action
    if standard:
        animation_data['is_moving'] = False

        if player_map_x > 4790 and not (tumbler1 and tumbler2):
            new_map_x = min(new_map_x, 4790)

        if can_move and save_move:
            if keys[pygame.K_w]:
                new_map_y -= player_speed
                animation_data.update({'direction': 'up', 'is_moving': True})
            if keys[pygame.K_s]:
                new_map_y += player_speed
                animation_data.update({'direction': 'down', 'is_moving': True})
            if keys[pygame.K_a]:
                new_map_x -= player_speed
                animation_data.update({'direction': 'left', 'is_moving': True})
            if keys[pygame.K_d]:
                new_map_x += player_speed
                animation_data.update({'direction': 'right', 'is_moving': True})

        # Обновление анимации
        if animation_data['is_moving']:
            animation_data['timer'] += delta_time
            if animation_data['timer'] >= animation_data['speed']:
                animation_data['timer'] = 0
                animation_data['frame'] = (animation_data['frame'] + 1) % 4
        else:
            animation_data['frame'] = 0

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

        # Calculate camera offset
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

        current_image = player_animations[animation_data['direction']][animation_data['frame']]

        # Check for interaction with save zone 1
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

        if score >= 1 and not toriel_visible:
            toriel_visible = True
            toriel_state = "talking"
            toriel_message_index = 0
            typing_text = ""
            typing_progress = 0

        if toriel_visible:
            target = toriel_path[toriel_current_point]
            if toriel_state == "walking":
                toriel_direction = get_toriel_direction(toriel_x, toriel_y, target["x"], target["y"])

            if toriel_state == "walking":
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
                if distance < 5:  # Если достигли точки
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
                start_toriel_dialog(toriel_path[toriel_current_point]["mes"])
                if toriel_current_point == 28 and score == 1:
                    toriel_current_point += 1
                can_move = False

            elif toriel_state == "talking":
                update_toriel_dialog(delta_time)

            elif toriel_state == "teleporting":
                can_move = True
                next_target = toriel_path[toriel_current_point]
                toriel_x, toriel_y = next_target["x"], next_target["y"]

                if next_target["wait"]:
                    toriel_state = "waiting"
                else:
                    toriel_state = "walking"

            elif toriel_state == "waiting":
                can_move = True
                if toriel_current_point in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 24, 25, 26, 27, 28, 29, 30]:
                    toriel_direction = "down"
                elif toriel_current_point in [21, 22, 23]:
                    toriel_direction = "left"

                player_screen_pos = (player_x, player_y)
                toriel_screen_pos = (toriel_x - camera_offset_x, toriel_y - camera_offset_y)
                if is_in_interaction_range(player_screen_pos, toriel_screen_pos, interaction_range + 30):
                    if toriel_current_point < len(toriel_path) - 1:  # Если есть куда идти дальше
                        toriel_state = "walking"

            if toriel_visible and toriel_state != "hidden":
                toriel_screen_x = toriel_x - camera_offset_x
                toriel_screen_y = toriel_y - camera_offset_y

                # Получаем текущий спрайт
                current_sprite = toriel_sprites[toriel_direction][toriel_animation_frame]

                # Отрисовываем с центром в точке toriel_x, toriel_y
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
            if score < 2 and mercy < 1:
                fight_start.play()
                standard = False
                dummy = True

        screen.blit(current_image, (player_x, player_y))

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

        # Draw forbidden areas
        #for zone in forbidden_zones:
        #pygame.draw.rect(screen, RED, (zone.x - camera_offset_x, zone.y - camera_offset_y, zone.width, zone.height))

    # Teleporting action
    if is_teleporting:
        if fade > 0:
            fade -= 3
        screen.fill((fade, fade, fade))
        if time.time() - teleport_start_time >= teleport_delay:
            player_map_x, player_map_y = player_tp_x, player_tp_y
            fade = 255
            is_teleporting = False
            standard = True
            if player_tp_x == 3035 and player_tp_y == -1710:
                fade_to_music("ruins", 1000)

    # Handle action choice
    if choosing_action:
        screen.fill(BLACK)
        draw_text("Choose Action:", 36, WHITE, SCREEN_WIDTH // 2 - 140, SCREEN_HEIGHT // 2 - 100)
        draw_text("1. Fight", 36, RED, SCREEN_WIDTH // 2 - 90, SCREEN_HEIGHT // 2 - 50)
        draw_text("2. Mercy", 36, BLUE, SCREEN_WIDTH // 2 - 90, SCREEN_HEIGHT // 2)

        if keys[pygame.K_1]:
            choosing_action = False
            battle_with_flowey = True
        elif keys[pygame.K_2]:
            choosing_action = False
            standard = True
            mercy += 1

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
                            save_game(player_map_x, player_map_y, score, mercy, current_track, current_lvl,
                                      current_save)
                            save_toriel_state()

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
                    saved = False

    # Battle mode (flowey)
    if battle_with_flowey:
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

                    draw_text(typing_text, 26, BLACK, 940, 105)

    # Menu mode (dummy)
    if dummy:
        fade_to_music("dummy", 1000)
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
                draw_text(f"{damage}", 90, RED, 620, 120)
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
                victory = False
                dummy = False
                standard = True
                victory_start_time = None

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
                    evaluate = False
                    standard = True
                    mercy += 1
                    fade_to_music("ruins", 1000)

            draw_text(typing_text, 50, WHITE, 120, 475)

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
