import pygame
import os
from math import sqrt

pygame.init()

#sound
pygame.mixer.init()
BULLET_FIRE_SOUND = pygame.mixer.Sound(os.path.join('pygame','duel', 'Assets', 'Gun+Silencer.mp3'))
BULLET_HIT_SOUND= pygame.mixer.Sound(os.path.join('pygame','duel', 'Assets', 'Grenade+1.mp3'))
#BO_WINS_SOUND = pygame.mixer.Sound(os.path.join('pygame','duel', 'Assets', 'Bowins.mp3'))
#CAI_WINS_SOUND = pygame.mixer.Sound(os.path.join('pygame','duel', 'Assets', 'caiwins.mp3'))
WIN_SOUND = pygame.mixer.Sound(os.path.join('pygame','duel', 'Assets', 'win.wav'))

#font
pygame.font.init()
HP_FONT = pygame.font.SysFont('comicsans', 10)
WINNER_FONT = pygame.font.SysFont(os.path.join('pygame','duel', 'Assets', 'chinese.msyh.ttf'), 80)

#const in capitals!
#main surfacce_create(1st step)
WIDTH, HEIGHT = 900, 500
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("space war2")

#colors collection in RGB
PINK = 220, 105, 225
BLACK = 0, 0, 0
RED = 255, 0, 0
YELLOW = 0, 255, 0
WHITE = 255, 255, 255

FPS = 60

#velocity
VEL = 6
BULLET_VEL = 8
MAX_BULLETS = 3

YELLOW_HIT = pygame.USEREVENT + 1
RED_HIT = pygame.USEREVENT +2

SHIP_WIDTH, SHIP_HEIGHT = 60, 60


#import characters and rotate & resize
YELLOW_SPACESHIP_IMAGE = pygame.image.load(os.path.join('pygame','duel', 'Assets', 'bo.png'))
YELLOW_SPACESHIP = pygame.transform.rotate( pygame.transform.scale(YELLOW_SPACESHIP_IMAGE, (SHIP_WIDTH, SHIP_HEIGHT)), 0)

RED_SPACESHIP_IMAGE = pygame.image.load(os.path.join('pygame','duel', 'Assets', 'cai.jpg'))
RED_SPACESHIP = pygame.transform.rotate( pygame.transform.scale(RED_SPACESHIP_IMAGE, (SHIP_WIDTH, SHIP_HEIGHT)), 0)

SPACE_BACKGROUND = pygame.transform.scale( pygame.image.load(os.path.join('pygame','duel', 'Assets', 'space.png')), (WIDTH, HEIGHT) )

#fill the screen with RGB collors
#update the display
def draw_window(red, yellow, red_bullets, yellow_bullets, red_hp, yellow_hp):
    #background
    WIN.blit(SPACE_BACKGROUND, (0, 0))

    #HP info
    red_hp_text = HP_FONT.render("RED HP: "+ str(red_hp), 1, WHITE)
    yellow_hp_text = HP_FONT.render('YELLOW HP: '+ str(yellow_hp), 1, WHITE)
    WIN.blit(red_hp_text, (10, 10))
    WIN.blit(yellow_hp_text, (500, 10))

    #characters
    WIN.blit(YELLOW_SPACESHIP, (yellow.x, yellow.y))
    WIN.blit(RED_SPACESHIP, (red.x, red.y))

    #bullets
    for bullet in red_bullets:
        pygame.draw.rect(WIN, RED, bullet)

    for bullet in yellow_bullets:
        pygame.draw.rect(WIN, YELLOW, bullet)

    pygame.display.update()

def draw_winner(winner_text):
    draw_text = WINNER_FONT.render(winner_text, 1, WHITE)
    WIN.blit(draw_text, (WIDTH/2 - draw_text.get_width()/2, HEIGHT/2 -draw_text.get_height()/2))
    pygame.display.update()
    pygame.time.delay(5000)

#red controls
def red_handle_movement(keys_pressed, red):
        if keys_pressed[pygame.K_a] and red.x - VEL>0: #LEFT
            red.x -= VEL
        if keys_pressed[pygame.K_w] and red.y - VEL>0: #UP
            red.y -= VEL
        if keys_pressed[pygame.K_d] and red.x + VEL< 850: #RIGHT
            red.x += VEL
        if keys_pressed[pygame.K_s] and red.y + VEL< HEIGHT -55: #DOWN
            red.y += VEL

#yellow controls
def yellow_handle_movement(keys_pressed, yellow):
        if keys_pressed[pygame.K_LEFT] and yellow.x - VEL > 0: #LEFT
            yellow.x -= VEL
        if keys_pressed[pygame.K_UP] and yellow.y - VEL>0: #UP
            yellow.y -= VEL
        if keys_pressed[pygame.K_RIGHT] and yellow.x + VEL <850: #RIGHT
            yellow.x += VEL
        if keys_pressed[pygame.K_DOWN] and yellow.y + VEL < HEIGHT - 55: #DOWN
            yellow.y += VEL

#bullets trajectories
def handle_bullets(red_bullets, yellow_bullets, red, yellow):
    #homing missiless
    x_displacement = int((yellow.x + SHIP_WIDTH/2) - (red.x + SHIP_WIDTH/2))
    y_displacement = int((yellow.y + SHIP_HEIGHT/2)- (red.y +SHIP_HEIGHT/2))
    displacement = sqrt(x_displacement**2 + y_displacement**2)
    x_velocity = (x_displacement/displacement) * BULLET_VEL
    y_velocity = (y_displacement/displacement) * BULLET_VEL

    for bullet in red_bullets:
        bullet.x += x_velocity
        bullet.y += y_velocity
        if yellow.colliderect(bullet):
            pygame.event.post(pygame.event.Event(YELLOW_HIT))
            red_bullets.remove(bullet)
        if bullet.x > 900:
            red_bullets.remove(bullet)
        if bullet.x < 0:
            red_bullets.remove(bullet)
        if bullet.y < 0:
            red_bullets.remove(bullet)
        if bullet.y > 500:
            red_bullets.remove(bullet)

    for bullet in yellow_bullets:
        bullet.x -= x_velocity
        bullet.y -= y_velocity
        if red.colliderect(bullet):
            pygame.event.post(pygame.event.Event(RED_HIT))
            yellow_bullets.remove(bullet)
        if bullet.x > 900:
            yellow_bullets.remove(bullet)
        if bullet.x < 0:
            yellow_bullets.remove(bullet)
        if bullet.y < 0:
            yellow_bullets.remove(bullet)
        if bullet.y > 500:
            yellow_bullets.remove(bullet)

def main():
    #def hitbox
    red = pygame.Rect(100, 300, SHIP_WIDTH, SHIP_HEIGHT)
    yellow = pygame.Rect(700, 300, SHIP_WIDTH, SHIP_HEIGHT)

    #bullets
    red_bullets = []
    yellow_bullets = []

    #health
    red_hp = 10
    yellow_hp = 10

    clock = pygame.time.Clock()

    run = True
    while run:
        #run the game at FPS
        clock.tick(FPS)

        #when a key is pressed
        for event in pygame.event.get():
            #quit the game when close window key is pressed
            if event.type == pygame.QUIT:
                run = False

            #if "fire" button is pressed
            if event.type == pygame.KEYDOWN:
                #red gun
                if event.key == pygame.K_LCTRL and len(red_bullets) < MAX_BULLETS:
                    bullet = pygame.Rect(red.x + 40, red.y + 26, 10, 5)
                    red_bullets.append(bullet)
                    BULLET_FIRE_SOUND.play()

                #yellow gun
                if event.key == pygame.K_RCTRL and len(yellow_bullets) < MAX_BULLETS:
                    bullet = pygame.Rect(yellow.x, yellow.y + 26, 10, 5)
                    yellow_bullets.append(bullet)
                    BULLET_FIRE_SOUND.play()
                
            #if hit
            if event.type == RED_HIT:
                print("red is hit!")
                print(red_hp)
                red_hp -= 1
                BULLET_HIT_SOUND.play()
            
            if event.type == YELLOW_HIT:
                print("yellow hit!")
                yellow_hp -= 1
                BULLET_HIT_SOUND.play()
            
            #deterine who wins
            winner_text = ''
            if red_hp <= 0:
                winner_text = "Hong Bo Wins!"
                #BO_WINS_SOUND.play()
            if yellow_hp <= 0:
                winner_text = "Cai Zong Wins!"
                #CAI_WINS_SOUND.play()
            if winner_text != '':
                WIN_SOUND.play()
                draw_winner(winner_text)
                main()

        #detect keyboard input
        keys_pressed = pygame.key.get_pressed()

        #spaceship flight control
        red_handle_movement(keys_pressed, red)
        yellow_handle_movement(keys_pressed, yellow)
        #bullet trajectory
        handle_bullets(red_bullets, yellow_bullets, red, yellow)
        #display img
        draw_window(red, yellow, red_bullets, yellow_bullets, red_hp, yellow_hp)

            
    pygame.quit()

if __name__ == "__main__":
    main()