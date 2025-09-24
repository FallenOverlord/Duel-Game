import pygame
import os
from math import sqrt

# initialization
pygame.init()
pygame.mixer.init()
pygame.font.init()

class Game:
    def __init__(self):
        self.WIDTH, self.HEIGHT = 900, 500
        self.WIN = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        pygame.display.set_caption("洪博 VS 蔡总！")
        self.FPS = 60
        self.clock = pygame.time.Clock()

        self.players = [
            Player('bo.png', (100, 300)),
            Player('cai.jpg', (700, 300))
        ]

        self.running = False

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LCTRL and len(self.players[0].bullets) < self.players[0].MAX_BULLETS:
                    self.players[0].fire_bullet()
                # more controls here...

    def update(self):
        # update players and bullets here...
        pass

    def draw(self):
        # draw players, bullets, health bars, etc here...
        pass

    def main(self):
        self.running = True
        while self.running:
            self.clock.tick(self.FPS)
            self.handle_events()
            self.update()
            self.draw()

class Player:
    SHIP_WIDTH, SHIP_HEIGHT = 60, 60

    def __init__(self, image_path, initial_position):
        self.image = pygame.image.load(os.path.join('pygame', 'duel', 'Assets', image_path))
        self.image = pygame.transform.rotate(pygame.transform.scale(self.image, (self.SHIP_WIDTH, self.SHIP_HEIGHT)), 0)

        self.position = pygame.Rect(*initial_position, self.SHIP_WIDTH, self.SHIP_HEIGHT)
        self.bullets = []
        self.MAX_BULLETS = 3

    def fire_bullet(self):
        bullet = Bullet(self.position.x + 40, self.position.y + 26)
        self.bullets.append(bullet)

class Bullet:
    def __init__(self, x, y, velocity=8):
        self.position = pygame.Rect(x, y, 10, 5)
        self.velocity = velocity

if __name__ == "__main__":
    game = Game()
    game.main()
