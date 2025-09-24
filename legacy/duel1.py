import pygame
import time

# Initialize pygame
pygame.init()

# Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
BULLET_SPEED = 10

# Create the screen
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

# Bullet class
class Bullet:
    def __init__(self, start_x, start_y, target_x, target_y):
        self.x = start_x
        self.y = start_y
        self.target_x = target_x
        self.target_y = target_y
        self.is_alive = True

    def move(self):
        dx = self.target_x - self.x
        dy = self.target_y - self.y
        dist = max(abs(dx), abs(dy))
        if dist > 0:
            dx /= dist
            dy /= dist
            self.x += dx * BULLET_SPEED
            self.y += dy * BULLET_SPEED

        if (self.x < 0 or self.x > SCREEN_WIDTH or
            self.y < 0 or self.y > SCREEN_HEIGHT):
            self.is_alive = False

# Character class
class Character:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.bullets = []
        self.last_bullet_time = None

    def shoot(self, target_x, target_y):
        if (self.last_bullet_time is None or
            time.time() - self.last_bullet_time >= 1.0):
            self.bullets.append(Bullet(self.x, self.y, target_x, target_y))
            self.last_bullet_time = time.time()

    def update_bullets(self):
        for bullet in self.bullets:
            bullet.move()
        self.bullets = [bullet for bullet in self.bullets if bullet.is_alive]

# Create characters
player = Character(100, 100)
enemy = Character(700, 500)

# Game loop
running = True
while running:
    # Event loop
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Shooting logic
    player.shoot(enemy.x, enemy.y)
    enemy.shoot(player.x, player.y)

    # Update bullets
    player.update_bullets()
    enemy.update_bullets()

    # Draw game state here...
    # ...

    # Update display
    pygame.display.flip()

pygame.quit()
