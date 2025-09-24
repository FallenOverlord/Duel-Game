import pygame, sys

pygame.init()
clock = pygame.time.Clock()

#create a class
class Hero(pygame.sprite.Sprite):
    def __int__(self, width, height, pos_x, pos_y, color):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.center = [pos_x, pos_y]

bo = Hero(50, 50, 100, 100, (255, 255, 0))

hero_group = pygame.sprite.Group()
hero_group.add(bo)


SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 500

FPS = 60

WIN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    
    pygame.display.flip()
    hero_group.draw(WIN)
    clock.tick(FPS)