import pygame, sys, os, random

#basic settings
pygame.init()
clock = pygame.time.Clock()
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 500
hero_x = 50
hero_y = 50
rand_pos_x = random.randrange(0, SCREEN_WIDTH)
rand_pos_y = random.randrange(0, SCREEN_HEIGHT)
FPS = 60
WIN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.mouse.set_visible(False)
pygame.display.set_caption("2.0 test_version")

#load image assets
MOUNTAIN_BACKGROUND = pygame.transform.scale( pygame.image.load(os.path.join('pygame','duel', 'Assets', 'rock.png')), (SCREEN_WIDTH, SCREEN_HEIGHT) )

#load sound effects



class Hero(pygame.sprite.Sprite):
    def __int__(self, picture_path, pos_x, pos_y):
        super().__init__()
        self.image = pygame.transform.scale( pygame.image.load(os.path.join('pygame','duel', 'Assets', picture_path)), (hero_x, hero_y) )
        self.rect = self.image.get_rect()
        self.rect.center = [pos_x, pos_y]

class Crosshair(pygame.sprite.Sprite):
    def __init__(self, picture_path):
        super().__init__()
        self.image = pygame.transform.scale( pygame.image.load(os.path.join('pygame','duel', 'Assets', picture_path)), (30, 30) )
        self.rect = self.image.get_rect()
        self.select = pygame.mixer.Sound(os.path.join('pygame','duel', 'Assets', 'Gun+Silencer.mp3'))
    
    def select(self):
        self.select.play()

    def update(self):
        self.rect.center = pygame.mouse.get_pos()

bo = Hero('pill.png')
Hero_group = pygame.sprite.Group()


crosshair = Crosshair('pill.png')
crosshair_group = pygame.sprite.Group()
crosshair_group.add(crosshair)


def draw_window():
    WIN.blit(MOUNTAIN_BACKGROUND, (0, 0))
    crosshair_group.draw(WIN)

    pygame.display.update()

#game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            print("selected")
            crosshair.select()

    draw_window()
    clock.tick(FPS)