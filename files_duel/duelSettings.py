import pygame
import os
from math import sqrt

# Initialize pygame mixer
pygame.mixer.init()

# Define the base path as an absolute path
base_path = 'E:/用户/桌面/王中意/图书馆/codes/pygame/duel/Assets'

# Load sounds with absolute paths
BULLET_FIRE_SOUND = pygame.mixer.Sound(f'{base_path}/Grenade+1.mp3')
BULLET_HIT_SOUND = pygame.mixer.Sound(f'{base_path}/Grenade+1.mp3')
WIN_SOUND = pygame.mixer.Sound(f'{base_path}/win.wav')
BGM = pygame.mixer.Sound(f'{base_path}/caivshong_bgm.wav')
HEALING = pygame.mixer.Sound(f'{base_path}/heal.wav')
TURBO = pygame.mixer.Sound(f'{base_path}/turbo.mp3')
STRIKE = pygame.mixer.Sound(f'{base_path}/bo_strike.wav')
SUPPRESION = pygame.mixer.Sound(f'{base_path}/suppresion.wav')
BLOCK = pygame.mixer.Sound(f'{base_path}/block.wav')
FREEZE = pygame.mixer.Sound(f'{base_path}/freeze.wav')
EAT = pygame.mixer.Sound(f'{base_path}/eat.ogg')
CAHRGE = pygame.mixer.Sound(f'{base_path}/charge.wav')
HURT = pygame.mixer.Sound(f'{base_path}/hurt.mp3')
READY = pygame.mixer.Sound(f'{base_path}/ready.flac')
FIRE = pygame.mixer.Sound(f'{base_path}/fire.flac')

# Initialize pygame font
pygame.font.init()
HP_FONT = pygame.font.SysFont('comicsans', 8)
WINNER_FONT = pygame.font.SysFont(f'{base_path}/chinese.msyh.ttf', 80)
WARNING_FONT = pygame.font.SysFont('Trebuchet MS', 10)

# Constants in capitals
WIDTH, HEIGHT = 900, 500
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("洪博 VS 蔡总！")

# Colors collection in RGB
PINK = (220, 105, 225)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
YELLOW = (0, 255, 0)
WHITE = (255, 255, 255)
BLOOD = (220, 0, 0)
PURPLE = (153, 51, 255)
GOLD = (255, 255, 0)

FPS = 60
SHIP_WIDTH, SHIP_HEIGHT = 60, 60

YELLOW_HIT = pygame.USEREVENT + 1
RED_HIT = pygame.USEREVENT + 2
RED_HEAL = pygame.USEREVENT + 3
YELLOW_HEAL = pygame.USEREVENT + 4
yellow_score = 0
red_score = 0

# Load images with absolute paths
YELLOW_SPACESHIP_IMAGE = pygame.image.load(f'{base_path}/bo.png')
YELLOW_SPACESHIP = pygame.transform.rotate(pygame.transform.scale(YELLOW_SPACESHIP_IMAGE, (SHIP_WIDTH, SHIP_HEIGHT)), 0)

RED_SPACESHIP_IMAGE = pygame.image.load(f'{base_path}/cai.jpg')
RED_SPACESHIP = pygame.transform.rotate(pygame.transform.scale(RED_SPACESHIP_IMAGE, (SHIP_WIDTH, SHIP_HEIGHT)), 0)

CANDY_IMAGE = pygame.image.load(f'{base_path}/candy.jpg')
CANDY = pygame.transform.rotate(pygame.transform.scale(CANDY_IMAGE, (SHIP_WIDTH, SHIP_HEIGHT)), 0)

MIKE_IMAGE = pygame.image.load(f'{base_path}/mike.jpg')
MIKE = pygame.transform.rotate(pygame.transform.scale(MIKE_IMAGE, (SHIP_WIDTH, SHIP_HEIGHT)), 0)

SHIELD_IMAGE = pygame.image.load(f'{base_path}/shield.png')
SHIELD = pygame.transform.rotate(pygame.transform.scale(SHIELD_IMAGE, (SHIP_WIDTH, SHIP_HEIGHT)), 0)

LAU_IMAGE = pygame.image.load(f'{base_path}/lau.png')
LAU = pygame.transform.rotate(pygame.transform.scale(LAU_IMAGE, (SHIP_WIDTH, SHIP_HEIGHT)), 0)

MISSILE_IMAGE = pygame.image.load(f'{base_path}/missile.png')
MISSILE = pygame.transform.rotate(pygame.transform.scale(MISSILE_IMAGE, (SHIP_WIDTH * 5, SHIP_HEIGHT * 5)), 0)

FROST_IMAGE = pygame.image.load(f'{base_path}/frost.png')
FROST = pygame.transform.rotate(pygame.transform.scale(FROST_IMAGE, (SHIP_WIDTH, SHIP_HEIGHT)), 0)

MUSHROOM_IMAGE = pygame.image.load(f'{base_path}/mushroom.png')
MUSHROOM = pygame.transform.rotate(pygame.transform.scale(MUSHROOM_IMAGE, (SHIP_WIDTH // 2, SHIP_HEIGHT // 2)), 0)

BATTERY_IMAGE = pygame.image.load(f'{base_path}/battery.png')
BATTERY = pygame.transform.rotate(pygame.transform.scale(BATTERY_IMAGE, (SHIP_WIDTH // 2, SHIP_HEIGHT // 2)), 0)

REFLE_IMAGE = pygame.image.load(f'{base_path}/rifle.png')
REFLE = pygame.transform.rotate(pygame.transform.scale(REFLE_IMAGE, (SHIP_WIDTH, SHIP_HEIGHT)), 0)

BULLET_IMAGE = pygame.image.load(f'{base_path}/bullet.png')
BULLET = pygame.transform.rotate(pygame.transform.scale(BULLET_IMAGE, (SHIP_WIDTH, SHIP_HEIGHT)), 0)

FORCEFIELD_IMAGE = pygame.image.load(f'{base_path}/forcefield.png')
FORCEFIELD = pygame.transform.rotate(pygame.transform.scale(FORCEFIELD_IMAGE, (200, 200)), 0)

SPACE_BACKGROUND = pygame.transform.scale(pygame.image.load(f'{base_path}/space.png'), (WIDTH, HEIGHT))
